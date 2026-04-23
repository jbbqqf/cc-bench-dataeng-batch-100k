# staging table for responsibility
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_responsibility" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "responsibility"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["responsibility_id", "channel"]

  schema = jsonencode([
    { name = "responsibility_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "responsibility"
    layer  = "staging"
  }
}
