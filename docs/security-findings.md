# Security Findings - SecurePipe

## Scan Date
February 2025

## Bandit Findings

### B105 - Hardcoded Password (HIGH)
**File:** app/config.py, line 3
**Issue:** Secret key hardcoded as string literal
**Fix:** Moved to environment variable via os.environ.get()
**Status:** Resolved

### B608 - SQL Injection (MEDIUM)
**File:** app/routes/users.py, line 47
**Issue:** Raw SQL query built with string concatenation
**Fix:** Removed raw query, used SQLAlchemy ORM
**Status:** Resolved

## pip-audit Findings
No vulnerabilities found in current dependencies.

## Trivy Findings
**Base image:** python:3.11-slim
**Critical CVEs:** 0
**High CVEs:** None
**Action taken:** Used minimal slim image for reduced attack surface

## detect-secrets
Baseline established. No secrets detected in codebase.
