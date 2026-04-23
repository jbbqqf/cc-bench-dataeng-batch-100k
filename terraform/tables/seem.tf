# staging table for seem
# dana: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_seem" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "seem"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["seem_id", "source"]

  schema = jsonencode([
    { name = "seem_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "seem"
    layer  = "staging"
  }
}
