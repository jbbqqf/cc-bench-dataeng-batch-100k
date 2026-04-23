# staging table for true
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_true" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "true"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["true_id", "segment"]

  schema = jsonencode([
    { name = "true_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "true"
    layer  = "staging"
  }
}
