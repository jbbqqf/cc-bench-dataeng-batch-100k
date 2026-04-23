# staging table for probably
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_probably" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "probably"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["probably_id", "channel"]

  schema = jsonencode([
    { name = "probably_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "probably"
    layer  = "staging"
  }
}
