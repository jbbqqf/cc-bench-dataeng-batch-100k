# staging table for warehouse
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_warehouse" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "warehouse"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["warehouse_id", "device"]

  schema = jsonencode([
    { name = "warehouse_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "warehouse"
    layer  = "staging"
  }
}
