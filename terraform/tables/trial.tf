# staging table for trial
# sofia: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_trial" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "trial"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["trial_id", "device"]

  schema = jsonencode([
    { name = "trial_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "trial"
    layer  = "staging"
  }
}
