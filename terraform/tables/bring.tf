# staging table for bring
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_bring" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "bring"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["bring_id", "channel"]

  schema = jsonencode([
    { name = "bring_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "bring"
    layer  = "staging"
  }
}
