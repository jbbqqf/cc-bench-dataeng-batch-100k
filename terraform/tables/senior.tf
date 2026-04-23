# staging table for senior
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_senior" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "senior"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["senior_id", "segment"]

  schema = jsonencode([
    { name = "senior_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "senior"
    layer  = "staging"
  }
}
