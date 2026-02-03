# staging table for action
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_action" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "action"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["action_id", "source"]

  schema = jsonencode([
    { name = "action_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "action"
    layer  = "staging"
  }
}
