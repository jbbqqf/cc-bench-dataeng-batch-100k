# staging table for task
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_task" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "task"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["task_id", "device"]

  schema = jsonencode([
    { name = "task_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "task"
    layer  = "staging"
  }
}
