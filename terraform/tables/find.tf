# staging table for find
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_find" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "find"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["find_id", "device"]

  schema = jsonencode([
    { name = "find_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "find"
    layer  = "staging"
  }
}
