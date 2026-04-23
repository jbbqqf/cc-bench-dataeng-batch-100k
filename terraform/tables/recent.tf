# staging table for recent
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_recent" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "recent"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["recent_id", "source"]

  schema = jsonencode([
    { name = "recent_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "recent"
    layer  = "staging"
  }
}
