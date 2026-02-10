# staging table for ask
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_ask" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ask"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["ask_id", "country"]

  schema = jsonencode([
    { name = "ask_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ask"
    layer  = "staging"
  }
}
