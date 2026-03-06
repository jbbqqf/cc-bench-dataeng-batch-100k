# staging table for edge
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_edge" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "edge"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["edge_id", "device"]

  schema = jsonencode([
    { name = "edge_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "edge"
    layer  = "staging"
  }
}
