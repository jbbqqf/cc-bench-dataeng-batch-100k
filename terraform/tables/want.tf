# staging table for want
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_want" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "want"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["want_id", "region"]

  schema = jsonencode([
    { name = "want_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "want"
    layer  = "staging"
  }
}
