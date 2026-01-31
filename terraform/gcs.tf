# Data-lake bucket + lifecycle. Raw landing files, spark scratch, and the
# Dataproc init/job staging all live under prefixes in here.

resource "google_storage_bucket" "data_lake" {
  name     = local.data_lake_bucket
  project  = var.project_id
  location = var.region

  # europe-west1 single region (matches BQ datasets) -- we do NOT want a
  # multi-region bucket here, cross-region egress to BQ load jobs got pricey.
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  force_destroy               = false

  # Roll cold landing data down to cheaper storage, then expire. Marts/exports
  # live in BQ, so the lake itself is mostly transient raw + scratch.
  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type          = "SetStorageClass"
      storage_class = "NEARLINE"
    }
  }

  lifecycle_rule {
    condition {
      age = 90
    }
    action {
      type          = "SetStorageClass"
      storage_class = "COLDLINE"
    }
  }

  lifecycle_rule {
    # hard delete after ~13 months. spark scratch under tmp/ gets a shorter
    # leash below.
    condition {
      age = 400
    }
    action {
      type = "Delete"
    }
  }

  lifecycle_rule {
    condition {
      age            = 7
      matches_prefix = ["tmp/", "spark-staging/"]
    }
    action {
      type = "Delete"
    }
  }

  versioning {
    enabled = false
  }

  labels = local.common_labels
}

# Folder-ish placeholder objects so the prefixes show up in the console and the
# spark job's staging path exists on first run.
resource "google_storage_bucket_object" "spark_staging_prefix" {
  name    = "spark-staging/.keep"
  bucket  = google_storage_bucket.data_lake.name
  content = "managed by terraform\n"
}
