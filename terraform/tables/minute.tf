# staging table for minute
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_minute" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "minute"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["minute_id", "region"]

  schema = jsonencode([
    { name = "minute_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "minute"
    layer  = "staging"
  }
}
