# staging table for eye
# sofia: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_eye" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "eye"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["eye_id", "device"]

  schema = jsonencode([
    { name = "eye_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "eye"
    layer  = "staging"
  }
}
