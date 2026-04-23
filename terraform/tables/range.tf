# staging table for range
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_range" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "range"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["range_id", "country"]

  schema = jsonencode([
    { name = "range_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "range"
    layer  = "staging"
  }
}
