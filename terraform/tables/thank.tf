# staging table for thank
# tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_thank" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "thank"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["thank_id", "channel"]

  schema = jsonencode([
    { name = "thank_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "thank"
    layer  = "staging"
  }
}
