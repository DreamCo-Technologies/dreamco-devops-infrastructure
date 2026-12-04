# Operations

Infrastructure configuration validation and deployment guardrails.

Buddy discovers this repository through dreamco-repo.json and a reviewed adapter. CI is validation-only. No credentials are required for local tests. GPU or production integrations must remain disabled until explicitly configured, reviewed, and benchmarked.

Local tests: PYTHONPATH=src python -m unittest discover -s tests -v

Release only after CI passes, contracts are reviewed, and the central registry pins the approved commit SHA.


## Buddy capability manifest

`.dreamco/capability.json` declares release-policy validation only. It does not provision infrastructure, alter cloud resources, deploy software, or execute production changes.
