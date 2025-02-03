# SecurePipe

A Python REST API with a full DevSecOps security gate built around it
using GitHub Actions.

## What it does
User Management API (Flask + SQLite) secured by a CI/CD pipeline that
runs 5 automated security checks on every PR. Nothing reaches main
without passing all gates.

## Security Pipeline
| Tool           | Purpose                        | Blocks merge |
|----------------|-------------------------------|--------------|
| Bandit         | Python static analysis (SAST) | Yes          |
| pip-audit      | Dependency CVE scanning        | Yes          |
| detect-secrets | Hardcoded secret detection     | Yes          |
| Trivy          | Container image CVE scan       | Yes          |
| pytest         | Automated test suite           | Yes          |

## How to run
```bash
git clone https://github.com/Srikanth-Mogadati/securepipe
cd securepipe
pip install -r requirements.txt

# Run tests
pytest tests/ -v --cov=app

# Run with Docker
docker-compose up --build
```

## Run pipeline locally
```bash
act pull_request
```

## Branches
- **main** — clean, all pipeline checks pass
- **vulnerable** — intentional B105 + B608 findings, pipeline fails
- **fix/security-issues** — shows the fix and clean pipeline run

## Security Findings
See docs/security-findings.md for full findings and fixes.
