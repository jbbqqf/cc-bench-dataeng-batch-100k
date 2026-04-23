# staging table for send
# marcus: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_send" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "send"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["send_id", "channel"]

  schema = jsonencode([
    { name = "send_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "send"
    layer  = "staging"
  }
}
