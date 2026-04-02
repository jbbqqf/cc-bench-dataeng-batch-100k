# staging table for law
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_law" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "law"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["law_id", "channel"]

  schema = jsonencode([
    { name = "law_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "law"
    layer  = "staging"
  }
}
