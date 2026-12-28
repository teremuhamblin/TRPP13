#!/usr/bin/env bash
set -euo pipefail
REPO="<votre-compte>/TRPP13"

gh api repos/$REPO/milestones -f title="v1.0 — Fondations" -f state=open \
  -f description="Structure du dépôt, licence, gouvernance, CI, modèle de menaces." -f due_on="2027-02-04T00:00:00Z"

gh issue create -R $REPO --title "🎖️ v1.0 — Fondations" \
  --milestone "v1.0 — Fondations" --label "roadmap,enhancement" \
  --body-file issue_v1.0.md

git tag -a v1.0.0 -m "TRPP13 v1.0.0 — Fondations"
git push origin v1.0.0
gh release create v1.0.0 -R $REPO --title "v1.0.0 — Fondations" \
  --notes-file release_v1.0.0.md --prerelease
