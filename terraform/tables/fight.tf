# staging table for fight
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_fight" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fight"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["fight_id", "channel"]

  schema = jsonencode([
    { name = "fight_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fight"
    layer  = "staging"
  }
}
