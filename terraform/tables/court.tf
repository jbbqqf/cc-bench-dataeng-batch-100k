# staging table for court
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_court" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "court"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["court_id", "channel"]

  schema = jsonencode([
    { name = "court_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "court"
    layer  = "staging"
  }
}
