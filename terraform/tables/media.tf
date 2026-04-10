# staging table for media
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_media" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "media"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["media_id", "segment"]

  schema = jsonencode([
    { name = "media_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "media"
    layer  = "staging"
  }
}
