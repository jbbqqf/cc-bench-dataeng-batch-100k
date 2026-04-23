# staging table for stop
# henrik: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_stop" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "stop"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["stop_id", "region"]

  schema = jsonencode([
    { name = "stop_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "stop"
    layer  = "staging"
  }
}
