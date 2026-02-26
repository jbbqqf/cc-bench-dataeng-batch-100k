# staging table for cost
# sofia: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_cost" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cost"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["cost_id", "source"]

  schema = jsonencode([
    { name = "cost_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cost"
    layer  = "staging"
  }
}
