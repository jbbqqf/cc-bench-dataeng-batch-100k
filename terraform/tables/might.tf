# staging table for might
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_might" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "might"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["might_id", "channel"]

  schema = jsonencode([
    { name = "might_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "might"
    layer  = "staging"
  }
}
