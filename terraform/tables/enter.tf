# staging table for enter
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_enter" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "enter"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["enter_id", "segment"]

  schema = jsonencode([
    { name = "enter_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "enter"
    layer  = "staging"
  }
}
