# PFA – Secure CI/CD pipeline (DevSecOps)

## Run locally
    docker compose up --build      # http://localhost:8000

## Pipeline
tests + secrets + SAST + SCA/IaC -> image scan + SBOM -> staging + DAST

## Security policy (quality gates)
| Control | Tool | Blocks on |
|---|---|---|
| Secrets | Gitleaks (current files) | any finding |
| SAST | Semgrep | any finding |
| Dependencies / Dockerfile | Trivy | HIGH, CRITICAL |
| Image | Trivy | HIGH, CRITICAL with a fix available |
| DAST | ZAP baseline | rules set to FAIL; warnings are audit only |

Exceptions: documented, justified and time-limited (e.g. `.trivyignore`).

## Not done yet
Image signing (Cosign), Vault, Kubernetes/GitOps, Terraform, DefectDojo/Grafana,
Git history secret scan, pre-commit hooks, pinning actions/images by digest.
