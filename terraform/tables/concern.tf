# staging table for concern
# dana: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_concern" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "concern"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["concern_id", "source"]

  schema = jsonencode([
    { name = "concern_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "concern"
    layer  = "staging"
  }
}
