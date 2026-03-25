# staging table for hour
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_hour" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hour"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["hour_id", "segment"]

  schema = jsonencode([
    { name = "hour_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hour"
    layer  = "staging"
  }
}
