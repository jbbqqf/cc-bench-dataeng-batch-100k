# staging table for get
# marcus: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_get" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "get"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["get_id", "category"]

  schema = jsonencode([
    { name = "get_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "get"
    layer  = "staging"
  }
}
