"""GCS helpers for the landing zone. Lazy-imports the storage client."""
from __future__ import annotations

import posixpath
from typing import Iterator

from .config import settings
from .logging_utils import get_logger

log = get_logger(__name__)


def _client():
    from google.cloud import storage  # lazy

    return storage.Client(project=settings.project_id)


def landing_path(*parts: str) -> str:
    """Build a gs:// path under the data-lake landing prefix."""
    return "gs://" + posixpath.join(settings.lake_bucket, "landing", *parts)


def list_blobs(prefix: str) -> Iterator[str]:
    bucket = settings.lake_bucket
    for b in _client().list_blobs(bucket, prefix=prefix):
        yield b.name


def download_text(blob_path: str) -> str:
    bucket, _, name = blob_path.removeprefix("gs://").partition("/")
    blob = _client().bucket(bucket).blob(name)
    return blob.download_as_text()
