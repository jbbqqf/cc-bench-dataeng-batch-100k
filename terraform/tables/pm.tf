# staging table for pm
# dana: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_pm" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "pm"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["pm_id", "segment"]

  schema = jsonencode([
    { name = "pm_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "pm"
    layer  = "staging"
  }
}
