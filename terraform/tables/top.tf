# staging table for top
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_top" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "top"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["top_id", "category"]

  schema = jsonencode([
    { name = "top_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "top"
    layer  = "staging"
  }
}
