# staging table for explain
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_explain" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "explain"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["explain_id", "region"]

  schema = jsonencode([
    { name = "explain_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "explain"
    layer  = "staging"
  }
}
