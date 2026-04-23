# staging table for up
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_up" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "up"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["up_id", "channel"]

  schema = jsonencode([
    { name = "up_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "up"
    layer  = "staging"
  }
}
