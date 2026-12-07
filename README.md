# dreamco-devops-infrastructure

Infrastructure engineering, CI/CD, deployment automation, and cloud operations for the DreamCo engineering network.

## Working vertical slice

This repository provides a fail-closed infrastructure-manifest validator. It rejects unapproved public exposure, wildcard/admin permissions, unencrypted storage, missing owners, invalid environments, duplicate resource names, and missing rollback plans. It validates manifests only; it does not provision or deploy infrastructure.

## Development

```bash
python -m pip install --no-deps --no-build-isolation .
python -m unittest discover -s tests -v
```

Any actual cloud deployment requires a separate approved provider adapter, credentials, budget, change window, and rollback evidence.
