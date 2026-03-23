# staging table for high
# tomasz: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_high" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "high"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["high_id", "device"]

  schema = jsonencode([
    { name = "high_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "high"
    layer  = "staging"
  }
}
