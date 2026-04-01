# staging table for late
# henrik: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_late" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "late"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["late_id", "channel"]

  schema = jsonencode([
    { name = "late_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "late"
    layer  = "staging"
  }
}
