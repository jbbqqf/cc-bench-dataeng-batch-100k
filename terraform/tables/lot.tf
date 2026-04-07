# staging table for lot
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_lot" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "lot"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["lot_id", "category"]

  schema = jsonencode([
    { name = "lot_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "lot"
    layer  = "staging"
  }
}
