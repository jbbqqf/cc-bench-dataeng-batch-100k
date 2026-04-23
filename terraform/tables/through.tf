# staging table for through
# sofia: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_through" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "through"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["through_id", "source"]

  schema = jsonencode([
    { name = "through_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "through"
    layer  = "staging"
  }
}
