# staging table for new
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_new" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "new"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["new_id", "segment"]

  schema = jsonencode([
    { name = "new_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "new"
    layer  = "staging"
  }
}
