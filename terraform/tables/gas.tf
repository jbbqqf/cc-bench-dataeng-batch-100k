# staging table for gas
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_gas" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "gas"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["gas_id", "category"]

  schema = jsonencode([
    { name = "gas_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "gas"
    layer  = "staging"
  }
}
