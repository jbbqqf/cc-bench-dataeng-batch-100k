# staging table for without
# dana: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_without" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "without"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["without_id", "channel"]

  schema = jsonencode([
    { name = "without_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "without"
    layer  = "staging"
  }
}
