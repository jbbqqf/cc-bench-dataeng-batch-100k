# staging table for address
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_address" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "address"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["address_id", "country"]

  schema = jsonencode([
    { name = "address_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "address"
    layer  = "staging"
  }
}
