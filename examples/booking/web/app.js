/* Shared browser UI for /drf and /fastapi booking backends.
 * Handles loading, empty inventory, pending-disable, success, 409 conflict
 * recovery (without silently changing selection), 401 session expiry, unknown
 * network outcomes, and stale-response cancellation on backend switch.
 */
(() => {
  const state = {
    backend: "/fastapi",
    token: null,
    username: null,
    selectedSlotId: null,
    pending: false,
    requestSeq: 0,
    controller: null,
  };

  const els = {
    backendSelect: document.getElementById("backend-select"),
    loginForm: document.getElementById("login-form"),
    usernameSelect: document.getElementById("username-select"),
    loginBtn: document.getElementById("login-btn"),
    logoutBtn: document.getElementById("logout-btn"),
    status: document.getElementById("status-banner"),
    slotsLoading: document.getElementById("slots-loading"),
    slotsEmpty: document.getElementById("slots-empty"),
    slotList: document.getElementById("slot-list"),
    bookBtn: document.getElementById("book-btn"),
    refreshBtn: document.getElementById("refresh-btn"),
    emptyRefreshBtn: document.getElementById("empty-refresh-btn"),
    bookingsSignedOut: document.getElementById("bookings-signed-out"),
    bookingList: document.getElementById("booking-list"),
  };

  function setStatus(kind, message, focus = false) {
    els.status.className = `status-banner visible ${kind}`;
    els.status.textContent = message;
    if (focus) els.status.focus();
  }

  function clearStatus() {
    els.status.className = "status-banner";
    els.status.textContent = "";
  }

  function clearSession(reason) {
    state.token = null;
    state.username = null;
    els.loginBtn.hidden = false;
    els.logoutBtn.hidden = true;
    els.usernameSelect.disabled = false;
    els.bookingsSignedOut.hidden = false;
    els.bookingList.innerHTML = "";
    if (reason) setStatus("warn", reason, true);
  }

  function updateBookButton() {
    els.bookBtn.disabled = state.pending || !state.token || state.selectedSlotId === null;
  }

  async function apiFetch(path, options = {}, seq = state.requestSeq) {
    const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
    if (state.token) headers["Authorization"] = `Bearer ${state.token}`;
    const resp = await fetch(`${state.backend}${path}`, {
      ...options,
      headers,
      signal: state.controller ? state.controller.signal : undefined,
    });
    if (seq !== state.requestSeq) {
      throw Object.assign(new Error("Stale response discarded"), { stale: true });
    }
    let body = null;
    if (resp.status !== 204) {
      try { body = await resp.json(); } catch (_) { body = null; }
    }
    return { status: resp.status, body };
  }

  function renderSlots(items) {
    els.slotList.innerHTML = "";
    els.slotsEmpty.hidden = items.length > 0;
    if (!items.some((s) => s.id === state.selectedSlotId && s.available)) {
      state.selectedSlotId = null;
    }
    for (const slot of items) {
      const li = document.createElement("li");
      li.className = `slot-item${slot.available ? "" : " taken"}`;
      const label = document.createElement("label");
      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = "slot";
      radio.value = String(slot.id);
      radio.disabled = !slot.available;
      radio.checked = state.selectedSlotId === slot.id;
      radio.addEventListener("change", () => {
        state.selectedSlotId = slot.id;
        updateBookButton();
      });
      label.appendChild(radio);
      label.appendChild(document.createTextNode(` Room ${slot.room} — ${slot.starts_at}`));

      const badge = document.createElement("span");
      badge.textContent = slot.available ? "Available" : "Reserved";
      li.appendChild(label);
      li.appendChild(badge);
      els.slotList.appendChild(li);
    }
    updateBookButton();
  }

  function renderBookings(items) {
    els.bookingList.innerHTML = "";
    if (!state.token) {
      els.bookingsSignedOut.hidden = false;
      return;
    }
    els.bookingsSignedOut.hidden = true;
    if (items.length === 0) {
      const li = document.createElement("li");
      li.textContent = "No active bookings.";
      els.bookingList.appendChild(li);
      return;
    }
    for (const b of items) {
      const li = document.createElement("li");
      li.className = "booking-item";
      const span = document.createElement("span");
      span.textContent = `#${b.id} — Room ${b.room} at ${b.starts_at}`;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = "Cancel";
      btn.addEventListener("click", () => cancelBooking(b.id));
      li.appendChild(span);
      li.appendChild(btn);
      els.bookingList.appendChild(li);
    }
  }

  async function refreshAll() {
    if (state.controller) state.controller.abort();
    state.controller = new AbortController();
    const seq = ++state.requestSeq;
    els.slotsLoading.hidden = false;
    try {
      const slotsRes = await apiFetch("/slots", { method: "GET" }, seq);
      if (slotsRes.status === 200) renderSlots(slotsRes.body.items || []);
      if (state.token) {
        const bRes = await apiFetch("/bookings", { method: "GET" }, seq);
        if (bRes.status === 401) {
          clearSession("Your session expired. Sign in again to view private bookings.");
        } else if (bRes.status === 200) {
          renderBookings(bRes.body.items || []);
        }
      }
    } catch (err) {
      if (!err.stale && err.name !== "AbortError") {
        setStatus("error", "Unable to reach the selected backend. Check if the service is running.", true);
      }
    } finally {
      if (seq === state.requestSeq) els.slotsLoading.hidden = true;
    }
  }

  async function bookSelected() {
    if (state.pending || !state.token || state.selectedSlotId === null) return;
    state.pending = true;
    updateBookButton();
    const chosenSlot = state.selectedSlotId;
    try {
      const res = await apiFetch("/bookings", {
        method: "POST",
        body: JSON.stringify({ slot_id: chosenSlot }),
      });
      if (res.status === 201) {
        setStatus("ok", `Confirmed booking #${res.body.id} for slot ${chosenSlot}.`, true);
        await refreshAll();
      } else if (res.status === 409) {
        const code = res.body?.error?.code || "conflict";
        setStatus("warn", `Slot ${chosenSlot} could not be booked (${code}). Availability refreshed; please choose another slot.`, true);
        await refreshAll();
      } else if (res.status === 401) {
        clearSession("Your session expired before booking. Please sign in again.");
      } else {
        setStatus("error", res.body?.error?.message || "Booking failed.", true);
      }
    } catch (err) {
      if (!err.stale) {
        setStatus("warn", "Connection lost after submitting. Outcome is unknown — refreshing your bookings before retrying.", true);
        await refreshAll();
      }
    } finally {
      state.pending = false;
      updateBookButton();
    }
  }

  async function cancelBooking(bookingId) {
    if (state.pending || !state.token) return;
    state.pending = true;
    updateBookButton();
    try {
      const res = await apiFetch(`/bookings/${bookingId}`, { method: "DELETE" });
      if (res.status === 204) {
        setStatus("ok", `Cancelled booking #${bookingId}. The slot is available again.`, true);
        await refreshAll();
      } else if (res.status === 401) {
        clearSession("Session expired. Sign in again to cancel.");
      } else {
        setStatus("error", res.body?.error?.message || "Could not cancel booking.", true);
      }
    } catch (err) {
      if (!err.stale) setStatus("warn", "Connection lost during cancellation. Refreshing to verify state.", true);
      await refreshAll();
    } finally {
      state.pending = false;
      updateBookButton();
    }
  }

  els.backendSelect.addEventListener("change", () => {
    state.backend = els.backendSelect.value;
    state.selectedSlotId = null;
    clearSession();
    clearStatus();
    setStatus("ok", `Switched to ${state.backend}. Loading isolated inventory…`);
    refreshAll();
  });

  els.loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const username = els.usernameSelect.value;
    try {
      const res = await apiFetch("/auth/login", {
        method: "POST",
        body: JSON.stringify({ username, password: "demo-password" }),
      });
      if (res.status === 200) {
        state.token = res.body.token;
        state.username = res.body.username;
        els.loginBtn.hidden = true;
        els.logoutBtn.hidden = false;
        els.usernameSelect.disabled = true;
        setStatus("ok", `Signed in as ${state.username} on ${state.backend}.`, true);
        await refreshAll();
      } else {
        setStatus("error", res.body?.error?.message || "Sign-in failed.", true);
      }
    } catch (_) {
      setStatus("error", "Sign-in request failed. Check backend availability.", true);
    }
  });

  els.logoutBtn.addEventListener("click", async () => {
    if (state.token) {
      try { await apiFetch("/auth/logout", { method: "POST" }); } catch (_) {}
    }
    clearSession("Signed out.");
    updateBookButton();
  });

  els.bookBtn.addEventListener("click", bookSelected);
  els.refreshBtn.addEventListener("click", refreshAll);
  els.emptyRefreshBtn.addEventListener("click", refreshAll);

  refreshAll();
})();
