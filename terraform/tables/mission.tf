# staging table for mission
# dana: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_mission" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "mission"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["mission_id", "device"]

  schema = jsonencode([
    { name = "mission_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "mission"
    layer  = "staging"
  }
}
