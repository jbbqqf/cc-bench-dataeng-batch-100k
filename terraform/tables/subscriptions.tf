# staging table for subscriptions
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_subscriptions" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "subscriptions"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["subscriptions_id", "source"]

  schema = jsonencode([
    { name = "subscriptions_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "subscriptions"
    layer  = "staging"
  }
}
