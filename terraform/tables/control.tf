# staging table for control
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_control" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "control"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["control_id", "segment"]

  schema = jsonencode([
    { name = "control_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "control"
    layer  = "staging"
  }
}
