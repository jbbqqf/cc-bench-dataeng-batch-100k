# staging table for dinner
# marcus: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_dinner" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "dinner"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["dinner_id", "region"]

  schema = jsonencode([
    { name = "dinner_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "dinner"
    layer  = "staging"
  }
}
