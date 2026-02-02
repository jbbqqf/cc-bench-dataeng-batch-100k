# staging table for account
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_account" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "account"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["account_id", "device"]

  schema = jsonencode([
    { name = "account_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "account"
    layer  = "staging"
  }
}
