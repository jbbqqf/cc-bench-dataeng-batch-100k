# staging table for future
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_future" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "future"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["future_id", "region"]

  schema = jsonencode([
    { name = "future_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "future"
    layer  = "staging"
  }
}
