PYTHON ?= python3

.PHONY: help validate docs check-drift links test doctest cli concurrency query-opt finder check-all

help:
	@echo "Available targets:"
	@echo "  validate     Validate data/*.json schemas, IDs, and cross-references"
	@echo "  docs         Regenerate Markdown docs, DIRECTORY.md, and docs/data/catalog.json"
	@echo "  check-drift  Fail if generated docs differ from data/*.json"
	@echo "  links        Verify all relative internal links, filename case, and anchors"
	@echo "  doctest      Run inline doctests on examples/first-booking/check.py"
	@echo "  test         Run first-booking, R01-R15 regression, and DB concurrency tests"
	@echo "  cli          Run the 30-second first-booking clean.csv check"
	@echo "  concurrency  Run two-connection commit/rollback partial unique index proof"
	@echo "  query-opt    Run N+1 vs single JOIN query count demonstration"
	@echo "  finder       Serve docs/ static resource finder on port 8090"
	@echo "  check-all    Run full local verification suite"

validate:
	$(PYTHON) scripts/validate_data.py

docs:
	$(PYTHON) scripts/generate_docs.py

check-drift:
	$(PYTHON) scripts/generate_docs.py --check

links:
	$(PYTHON) scripts/check_links.py

doctest:
	$(PYTHON) -m doctest -v examples/first-booking/check.py

cli:
	$(PYTHON) examples/first-booking/check.py examples/first-booking/clean.csv

concurrency:
	$(PYTHON) -m unittest examples.booking.contract.test_contract.DatabaseConcurrencyIntegrationTests -v

query-opt:
	$(PYTHON) examples/booking/query_optimization_demo.py

test:
	$(PYTHON) -m unittest discover -s examples/first-booking -v
	$(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) -m unittest examples.booking.contract.test_contract.DatabaseConcurrencyIntegrationTests -v

finder:
	$(PYTHON) -m http.server 8090 --directory docs

check-all: validate check-drift links doctest test query-opt
