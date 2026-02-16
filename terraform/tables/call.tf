# staging table for call
# henrik: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_call" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "call"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["call_id", "category"]

  schema = jsonencode([
    { name = "call_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "call"
    layer  = "staging"
  }
}
