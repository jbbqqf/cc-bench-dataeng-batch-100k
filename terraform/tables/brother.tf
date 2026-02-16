# staging table for brother
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_brother" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "brother"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["brother_id", "region"]

  schema = jsonencode([
    { name = "brother_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "brother"
    layer  = "staging"
  }
}
