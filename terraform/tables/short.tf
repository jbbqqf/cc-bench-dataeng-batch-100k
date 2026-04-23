# staging table for short
# tomasz: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_short" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "short"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["short_id", "device"]

  schema = jsonencode([
    { name = "short_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "short"
    layer  = "staging"
  }
}
