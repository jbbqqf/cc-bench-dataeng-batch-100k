# staging table for once
# tomasz: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_once" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "once"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["once_id", "category"]

  schema = jsonencode([
    { name = "once_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "once"
    layer  = "staging"
  }
}
