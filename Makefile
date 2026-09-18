.PHONY: verify test spec-check rag-check map-check harness-check secret-check traceability-check infra-check

verify:
	python3 scripts/verify_repo.py

test:
	python3 -m unittest discover -s tests -p 'test_*.py' -v

spec-check:
	python3 scripts/check_specs.py

rag-check:
	python3 scripts/check_rag.py

map-check:
	python3 scripts/check_maps.py

harness-check:
	python3 scripts/check_harness.py

secret-check:
	python3 scripts/check_secrets.py

traceability-check:
	python3 scripts/check_traceability.py

infra-check:
	python3 scripts/check_infra_safety.py
