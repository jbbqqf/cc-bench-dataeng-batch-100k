# staging table for nothing
# yuki: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_nothing" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "nothing"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["nothing_id", "device"]

  schema = jsonencode([
    { name = "nothing_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "nothing"
    layer  = "staging"
  }
}
