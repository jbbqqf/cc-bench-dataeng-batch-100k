# staging table for notifications
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_notifications" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "notifications"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["notifications_id", "source"]

  schema = jsonencode([
    { name = "notifications_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "notifications"
    layer  = "staging"
  }
}
