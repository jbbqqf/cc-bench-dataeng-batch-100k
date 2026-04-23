# staging table for store
# priya: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_store" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "store"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["store_id", "channel"]

  schema = jsonencode([
    { name = "store_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "store"
    layer  = "staging"
  }
}
