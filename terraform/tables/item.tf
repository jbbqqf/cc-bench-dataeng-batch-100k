# staging table for item
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_item" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "item"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["item_id", "device"]

  schema = jsonencode([
    { name = "item_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "item"
    layer  = "staging"
  }
}
