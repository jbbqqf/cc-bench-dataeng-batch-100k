# staging table for visit
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_visit" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "visit"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["visit_id", "channel"]

  schema = jsonencode([
    { name = "visit_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "visit"
    layer  = "staging"
  }
}
