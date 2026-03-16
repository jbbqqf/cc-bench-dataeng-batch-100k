# staging table for forget
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_forget" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "forget"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["forget_id", "region"]

  schema = jsonencode([
    { name = "forget_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "forget"
    layer  = "staging"
  }
}
