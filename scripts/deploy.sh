#!/usr/bin/env bash
# deploy.sh -- build + push the batch image and update the Cloud Run job.
#
# Normally CI does this (see .github/workflows/deploy.yml); this script is the
# manual escape hatch for hotfixes when Actions is down. Defaults to staging.
#
#   ./scripts/deploy.sh                 # staging, tag = git sha
#   ORBIT_ENV=prod ./scripts/deploy.sh  # prod  (asks for confirmation)
#
set -euo pipefail

ENV="${ORBIT_ENV:-staging}"
REGION="${ORBIT_REGION:-europe-west1}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

case "$ENV" in
    staging) PROJECT="orbit-data-staging" ;;
    prod)    PROJECT="orbit-data-prod" ;;
    *) echo "unknown ORBIT_ENV=$ENV (want staging|prod)" >&2; exit 1 ;;
esac

# Artifact Registry repo is 'orbit'; image name 'batch'.
TAG="$(git -C "$REPO_ROOT" rev-parse --short HEAD 2>/dev/null || echo manual)"
IMAGE="${REGION}-docker.pkg.dev/${PROJECT}/orbit/batch:${TAG}"
JOB_NAME="orbit-daily-batch"

if [ "$ENV" = "prod" ]; then
    read -r -p "Deploy ${IMAGE} to PROD? [y/N] " ans
    if [ "$ans" != "y" ] && [ "$ans" != "Y" ]; then
        echo "aborted" >&2
        exit 1
    fi
fi

echo "[deploy] building $IMAGE"
docker build -f "$REPO_ROOT/docker/Dockerfile" -t "$IMAGE" "$REPO_ROOT"

echo "[deploy] pushing $IMAGE"
docker push "$IMAGE"

echo "[deploy] updating Cloud Run job $JOB_NAME"
gcloud run jobs update "$JOB_NAME" \
    --project "$PROJECT" \
    --region "$REGION" \
    --image "$IMAGE" \
    --set-env-vars "ORBIT_ENV=${ENV}"

echo "[deploy] done -> $IMAGE"
