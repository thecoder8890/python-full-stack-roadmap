/* Static Resource Finder & Browser-Local Progress Tracker.
 * Loads ./data/catalog.json using relative paths so GitHub Pages subpaths work.
 */
(() => {
  const STORAGE_KEY = "pfsr_progress_v1";
  const MAX_IMPORT_BYTES = 128 * 1024;
  let catalog = { resources: [], tasks: [] };
  let completedSet = new Set();
  let storageAvailable = true;

  const els = {
    q: document.getElementById("q"),
    topic: document.getElementById("topic"),
    kind: document.getElementById("kind"),
    level: document.getElementById("level"),
    cost: document.getElementById("cost"),
    resetBtn: document.getElementById("reset-filters"),
    emptyResetBtn: document.getElementById("empty-reset"),
    copyLinkBtn: document.getElementById("copy-link"),
    resultCount: document.getElementById("result-count"),
    emptyState: document.getElementById("empty-state"),
    resultsList: document.getElementById("results-list"),
    taskList: document.getElementById("task-list"),
    progressSummary: document.getElementById("progress-summary"),
    progressStatus: document.getElementById("progress-status"),
    storageNote: document.getElementById("storage-note"),
    exportBtn: document.getElementById("export-progress"),
    importInput: document.getElementById("import-progress"),
    clearBtn: document.getElementById("clear-progress"),
  };

  function safeStorageGet() {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return new Set();
      const parsed = JSON.parse(raw);
      if (parsed && parsed.schema_version === 1 && Array.isArray(parsed.completed)) {
        return new Set(parsed.completed.filter((id) => typeof id === "string"));
      }
    } catch (_) {
      storageAvailable = false;
      els.storageNote.textContent = "Browser storage is unavailable. Progress is kept for this session only — use Export JSON to save a backup.";
    }
    return new Set();
  }

  function safeStorageSave() {
    if (!storageAvailable) return;
    try {
      const payload = {
        schema_version: 1,
        completed: Array.from(completedSet).sort(),
        updated_on: new Date().toISOString().slice(0, 10),
      };
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
    } catch (_) {
      storageAvailable = false;
    }
  }

  function readFiltersFromUrl() {
    const params = new URLSearchParams(window.location.search);
    els.q.value = params.get("q") || "";
    els.topic.value = params.get("topic") || "";
    els.kind.value = params.get("kind") || "";
    els.level.value = params.get("level") || "";
    els.cost.value = params.get("cost") || "";
  }

  function pushFiltersToUrl() {
    const params = new URLSearchParams();
    if (els.q.value.trim()) params.set("q", els.q.value.trim());
    if (els.topic.value) params.set("topic", els.topic.value);
    if (els.kind.value) params.set("kind", els.kind.value);
    if (els.level.value) params.set("level", els.level.value);
    if (els.cost.value) params.set("cost", els.cost.value);
    const qs = params.toString();
    const nextUrl = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
    window.history.replaceState(null, "", nextUrl);
  }

  function scoreMatch(item, q) {
    if (!q) return 3;
    const title = item.title.toLowerCase();
    if (title === q) return 0;
    if (title.startsWith(q)) return 1;
    if (title.includes(q) || item.provider.toLowerCase().includes(q)) return 2;
    return 3;
  }

  function renderResults() {
    const q = els.q.value.trim().toLowerCase();
    const topic = els.topic.value;
    const kind = els.kind.value;
    const level = els.level.value;
    const cost = els.cost.value;

    const matched = catalog.resources.filter((r) => {
      if (topic && !(r.topics || []).includes(topic)) return false;
      if (kind && !(r.kinds || [r.kind]).includes(kind)) return false;
      if (level && r.level !== level) return false;
      // R11: unknown cost must NEVER match confirmed free filter
      if (cost && r.cost !== cost) return false;
      if (q) {
        const hay = `${r.title} ${r.provider} ${(r.topics || []).join(" ")} ${r.reason || ""}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    matched.sort((a, b) => {
      const diff = scoreMatch(a, q) - scoreMatch(b, q);
      return diff !== 0 ? diff : a.title.localeCompare(b.title);
    });

    els.resultCount.textContent = `Showing ${matched.length} of ${catalog.resources.length} canonical resources.`;
    els.emptyState.hidden = matched.length > 0;
    els.resultsList.innerHTML = "";

    for (const r of matched.slice(0, 120)) {
      const li = document.createElement("li");
      li.className = "result-card";
      const h3 = document.createElement("h3");
      const a = document.createElement("a");
      a.href = r.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = r.title;
      h3.appendChild(a);

      const meta = document.createElement("div");
      meta.className = "meta-row";
      for (const label of [r.provider, r.kind, `level: ${r.level}`, `cost: ${r.cost}`, `review: ${r.review_status}`]) {
        const b = document.createElement("span");
        b.className = "badge";
        b.textContent = label;
        meta.appendChild(b);
      }
      const p = document.createElement("p");
      p.textContent = r.reason || "";

      li.appendChild(h3);
      li.appendChild(meta);
      li.appendChild(p);
      els.resultsList.appendChild(li);
    }
  }

  function renderTasks() {
    const validIds = new Set(catalog.tasks.map((t) => t.id));
    let doneCount = 0;
    els.taskList.innerHTML = "";
    for (const t of catalog.tasks) {
      const isDone = completedSet.has(t.id);
      if (isDone) doneCount++;
      const li = document.createElement("li");
      li.className = "task-row";
      const label = document.createElement("label");
      const cb = document.createElement("input");
      cb.type = "checkbox";
      cb.checked = isDone;
      cb.addEventListener("change", () => {
        if (cb.checked) completedSet.add(t.id);
        else completedSet.delete(t.id);
        safeStorageSave();
        renderTasks();
      });
      label.appendChild(cb);
      label.appendChild(document.createTextNode(` ${t.title} (${t.milestone}) — Evidence: ${t.evidence}`));
      li.appendChild(label);
      els.taskList.appendChild(li);
    }
    const validDone = Array.from(completedSet).filter((id) => validIds.has(id)).length;
    els.progressSummary.textContent = `${validDone} / ${catalog.tasks.length} completed`;
  }

  function exportProgressFile() {
    const payload = {
      schema_version: 1,
      completed: Array.from(completedSet).sort(),
      updated_on: new Date().toISOString().slice(0, 10),
    };
    const blob = new Blob([JSON.stringify(payload, null, 2) + "\n"], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "python-roadmap-progress.json";
    a.click();
    URL.revokeObjectURL(url);
  }

  function validateProgressImport(parsed) {
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) return "Root must be a JSON object.";
    const allowedKeys = new Set(["schema_version", "completed", "updated_on"]);
    for (const k of Object.keys(parsed)) {
      if (!allowedKeys.has(k)) return `Unexpected key: ${k}`;
    }
    if (parsed.schema_version !== 1) return `Unsupported schema_version: ${parsed.schema_version}`;
    if (!Array.isArray(parsed.completed)) return "Field 'completed' must be an array of task IDs.";
    if (!parsed.completed.every((id) => typeof id === "string" && /^[a-z0-9-]+$/.test(id))) {
      return "Every completed ID must be a lowercase slug string.";
    }
    return null;
  }

  async function init() {
    completedSet = safeStorageGet();
    try {
      const resp = await fetch("./data/catalog.json");
      catalog = await resp.json();
    } catch (_) {
      els.resultCount.textContent = "Could not load ./data/catalog.json. Serve docs/ over HTTP (see docs/README.md).";
      return;
    }

    const topics = Array.from(new Set(catalog.resources.flatMap((r) => r.topics || []))).sort();
    for (const t of topics) {
      const opt = document.createElement("option");
      opt.value = t;
      opt.textContent = t;
      els.topic.appendChild(opt);
    }

    readFiltersFromUrl();
    renderResults();
    renderTasks();

    for (const el of [els.q, els.topic, els.kind, els.level, els.cost]) {
      el.addEventListener("input", () => { pushFiltersToUrl(); renderResults(); });
      el.addEventListener("change", () => { pushFiltersToUrl(); renderResults(); });
    }
    const resetAll = () => {
      els.q.value = "";
      els.topic.value = "";
      els.kind.value = "";
      els.level.value = "";
      els.cost.value = "";
      pushFiltersToUrl();
      renderResults();
    };
    els.resetBtn.addEventListener("click", resetAll);
    els.emptyResetBtn.addEventListener("click", resetAll);

    els.copyLinkBtn.addEventListener("click", async () => {
      pushFiltersToUrl();
      try {
        await navigator.clipboard.writeText(window.location.href);
        els.resultCount.textContent = `Copied shareable filter URL (${els.resultCount.textContent})`;
      } catch (_) {
        els.resultCount.textContent = "Copy the URL from your browser address bar to share these filters.";
      }
    });

    window.addEventListener("popstate", () => { readFiltersFromUrl(); renderResults(); });

    els.exportBtn.addEventListener("click", exportProgressFile);

    els.importInput.addEventListener("change", async () => {
      const file = els.importInput.files?.[0];
      if (!file) return;
      if (file.size > MAX_IMPORT_BYTES) {
        els.progressStatus.textContent = "Import rejected: file exceeds 128 KB limit. Current progress unchanged.";
        return;
      }
      try {
        const parsed = JSON.parse(await file.text());
        const err = validateProgressImport(parsed);
        if (err) {
          els.progressStatus.textContent = `Import rejected: ${err} Current progress unchanged.`;
          return;
        }
        const validIds = new Set(catalog.tasks.map((t) => t.id));
        const deduped = Array.from(new Set(parsed.completed));
        const unknown = deduped.filter((id) => !validIds.has(id));
        const msg = `Import ${deduped.length} task(s)${unknown.length ? ` (${unknown.length} unknown IDs ignored)` : ""}?`;
        if (!window.confirm(msg)) {
          els.progressStatus.textContent = "Import cancelled. Current progress unchanged.";
          return;
        }
        completedSet = new Set(deduped.filter((id) => validIds.has(id)));
        safeStorageSave();
        renderTasks();
        els.progressStatus.textContent = `Imported ${completedSet.size} completed task(s).`;
      } catch (_) {
        els.progressStatus.textContent = "Import rejected: invalid JSON. Current progress unchanged.";
      } finally {
        els.importInput.value = "";
      }
    });

    els.clearBtn.addEventListener("click", () => {
      if (!window.confirm("Clear all local progress? Tip: click Export JSON first if you want a backup.")) return;
      completedSet.clear();
      safeStorageSave();
      renderTasks();
      els.progressStatus.textContent = "Local progress cleared.";
    });
  }

  init();
})();
