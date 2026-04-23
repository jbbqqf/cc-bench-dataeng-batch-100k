# staging table for sell
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_sell" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "sell"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["sell_id", "source"]

  schema = jsonencode([
    { name = "sell_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "sell"
    layer  = "staging"
  }
}
