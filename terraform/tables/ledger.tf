# staging table for ledger
# henrik: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_ledger" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ledger"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["ledger_id", "source"]

  schema = jsonencode([
    { name = "ledger_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ledger"
    layer  = "staging"
  }
}
