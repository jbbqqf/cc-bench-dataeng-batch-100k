# staging table for experience
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_experience" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "experience"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["experience_id", "segment"]

  schema = jsonencode([
    { name = "experience_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "experience"
    layer  = "staging"
  }
}
