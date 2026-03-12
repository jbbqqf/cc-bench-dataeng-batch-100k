# staging table for fast
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_fast" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fast"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["fast_id", "device"]

  schema = jsonencode([
    { name = "fast_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fast"
    layer  = "staging"
  }
}
