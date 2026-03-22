# staging table for health
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_health" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "health"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["health_id", "device"]

  schema = jsonencode([
    { name = "health_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "health"
    layer  = "staging"
  }
}
