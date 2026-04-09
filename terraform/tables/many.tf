# staging table for many
# tomasz: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_many" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "many"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["many_id", "segment"]

  schema = jsonencode([
    { name = "many_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "many"
    layer  = "staging"
  }
}
