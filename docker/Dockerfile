# Orbit batch image -- this is what the Cloud Run job runs.
# Built + pushed by .github/workflows/deploy.yml to Artifact Registry as
#   europe-west1-docker.pkg.dev/$PROJECT/orbit/batch:<sha>
#
# Keep it slim; the spark jobs use docker/Dockerfile.spark instead (dataproc base).
FROM python:3.11-slim AS base

# don't write .pyc, flush stdout so Cloud Logging sees logs in real time
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# tini gives us proper signal handling so Cloud Run can cancel a job cleanly.
# (without it SIGTERM was getting swallowed and jobs hung for the full timeout.)
RUN apt-get update \
    && apt-get install -y --no-install-recommends tini ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# install deps first so the layer caches when only source changes
COPY requirements.txt ./
RUN pip install -r requirements.txt

# now the package itself
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-deps .

# run as non-root. Cloud Run doesn't require it but our security review does.
RUN useradd --create-home --uid 1001 orbit
USER orbit

# default env -- deploy.yml overrides ORBIT_ENV=prod for the prod job
ENV ORBIT_ENV=staging \
    ORBIT_REGION=europe-west1

ENTRYPOINT ["tini", "--", "orbit"]
# no CMD on purpose: the Cloud Run job spec supplies the subcommand + args,
# e.g. ["daily-batch", "--date", "2026-05-01"]
