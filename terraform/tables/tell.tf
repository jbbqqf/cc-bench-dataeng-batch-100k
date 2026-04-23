# staging table for tell
# sofia: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_tell" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tell"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["tell_id", "region"]

  schema = jsonencode([
    { name = "tell_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tell"
    layer  = "staging"
  }
}
