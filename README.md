# Chaîne CI/CD sécurisée (DevSecOps)

Application de démonstration Flask + SQLite, conteneurisée, avec un pipeline GitHub Actions.

## Lancer en local

    docker compose up -d --build
    curl http://localhost:8000/

## Pipeline (`.github/workflows/devsecops.yml`)

```mermaid
flowchart LR
  secrets --> vault[vault-check]
  secrets & test & sast & sca[sca-and-iac] --> image
  image --> dast[staging-dast]
  dast --> sign[sign, main uniquement]
  dast --> k8s[deploy-k8s]
  dast --> tf[terraform-apply]
```

## Seuils bloquants

| Contrôle | Outil | Bloque sur |
|---|---|---|
| Qualité, tests | Ruff, pytest | tout échec |
| Secrets | Gitleaks (fichiers présents) | toute détection |
| SAST | Semgrep | toute détection |
| Dépendances, Dockerfile | Trivy | HIGH, CRITICAL |
| Image | Trivy | HIGH, CRITICAL avec correctif |
| DAST | ZAP baseline | règles FAIL (avertissements audités) |

Exceptions : justifiées, revues en pull request, réexaminées sous 30 jours.

## Contribuer

    pip install -r app/requirements.txt pytest ruff==0.14.0 pre-commit
    pre-commit install
    ruff check app tests && python -m pytest -q

Toute modification de `main` passe par une pull request avec commits signés.

## Autres éléments

- `kyverno/` et `k8s-policy-no-latest.yaml` : politiques d'admission (démontrées hors pipeline).
- `scripts/import_dojo.sh` : import du rapport Trivy dans DefectDojo (`DD_TOKEN` requis).

## Limites

Pas de production ni de supervision (Grafana), pas d'analyse de l'historique Git, Vault en mode dev.
