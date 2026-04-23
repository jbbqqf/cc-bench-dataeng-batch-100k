# staging table for six
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_six" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "six"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["six_id", "channel"]

  schema = jsonencode([
    { name = "six_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "six"
    layer  = "staging"
  }
}
