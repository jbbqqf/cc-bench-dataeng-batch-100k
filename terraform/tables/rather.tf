# staging table for rather
# sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_rather" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "rather"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["rather_id", "category"]

  schema = jsonencode([
    { name = "rather_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "rather"
    layer  = "staging"
  }
}
