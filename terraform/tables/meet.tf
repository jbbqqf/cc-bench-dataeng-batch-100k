# staging table for meet
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_meet" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "meet"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["meet_id", "segment"]

  schema = jsonencode([
    { name = "meet_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "meet"
    layer  = "staging"
  }
}
