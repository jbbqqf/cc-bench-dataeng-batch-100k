# staging table for close
# henrik: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_close" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "close"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["close_id", "category"]

  schema = jsonencode([
    { name = "close_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "close"
    layer  = "staging"
  }
}
