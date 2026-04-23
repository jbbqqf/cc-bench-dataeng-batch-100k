# staging table for power
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_power" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "power"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["power_id", "channel"]

  schema = jsonencode([
    { name = "power_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "power"
    layer  = "staging"
  }
}
