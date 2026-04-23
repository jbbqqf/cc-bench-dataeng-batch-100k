# staging table for work
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_work" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "work"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["work_id", "channel"]

  schema = jsonencode([
    { name = "work_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "work"
    layer  = "staging"
  }
}
