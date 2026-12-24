#!/usr/bin/env bash
set -euo pipefail
: "${DD_TOKEN:?Definir DD_TOKEN}"
DD_URL="${DD_URL:-http://localhost:8080}"
RUN=$(gh run list --branch main --status success --limit 1 --json databaseId --jq '.[0].databaseId')
TMP=$(mktemp -d)
gh run download "$RUN" -n trivy-report -D "$TMP"
curl -fsS "$DD_URL/api/v2/import-scan/" \
  -H "Authorization: Token $DD_TOKEN" \
  -F "scan_type=Trivy Scan" \
  -F "file=@$TMP/trivy.json" \
  -F "product_type_name=PFA" \
  -F "product_name=devsecops-demo" \
  -F "engagement_name=CI" \
  -F "auto_create_context=true" > /dev/null
echo "Rapport du run $RUN importe"
