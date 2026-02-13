# staging table for behavior
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_behavior" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "behavior"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["behavior_id", "source"]

  schema = jsonencode([
    { name = "behavior_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "behavior"
    layer  = "staging"
  }
}
