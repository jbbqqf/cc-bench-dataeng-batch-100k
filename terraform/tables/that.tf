# staging table for that
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_that" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "that"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["that_id", "device"]

  schema = jsonencode([
    { name = "that_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "that"
    layer  = "staging"
  }
}
