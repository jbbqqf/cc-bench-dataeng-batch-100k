# staging table for he
# dana: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_he" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "he"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["he_id", "country"]

  schema = jsonencode([
    { name = "he_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "he"
    layer  = "staging"
  }
}
