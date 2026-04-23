# staging table for require
# priya: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_require" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "require"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["require_id", "segment"]

  schema = jsonencode([
    { name = "require_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "require"
    layer  = "staging"
  }
}
