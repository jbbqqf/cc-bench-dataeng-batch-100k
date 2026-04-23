# staging table for prepare
# dana: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_prepare" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "prepare"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["prepare_id", "country"]

  schema = jsonencode([
    { name = "prepare_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "prepare"
    layer  = "staging"
  }
}
