# staging table for back
# dana: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_back" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "back"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["back_id", "source"]

  schema = jsonencode([
    { name = "back_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "back"
    layer  = "staging"
  }
}
