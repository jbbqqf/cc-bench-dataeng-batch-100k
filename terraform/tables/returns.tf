# staging table for returns
# tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_returns" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "returns"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["returns_id", "country"]

  schema = jsonencode([
    { name = "returns_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "returns"
    layer  = "staging"
  }
}
