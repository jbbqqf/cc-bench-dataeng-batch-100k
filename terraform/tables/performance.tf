# staging table for performance
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_performance" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "performance"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["performance_id", "category"]

  schema = jsonencode([
    { name = "performance_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "performance"
    layer  = "staging"
  }
}
