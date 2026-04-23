# staging table for rise
# dana: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_rise" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "rise"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["rise_id", "channel"]

  schema = jsonencode([
    { name = "rise_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "rise"
    layer  = "staging"
  }
}
