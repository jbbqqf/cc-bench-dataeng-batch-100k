# staging table for read
# yuki: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_read" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "read"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["read_id", "region"]

  schema = jsonencode([
    { name = "read_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "read"
    layer  = "staging"
  }
}
