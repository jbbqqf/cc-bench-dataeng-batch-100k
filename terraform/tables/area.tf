# staging table for area
# marcus: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_area" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "area"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["area_id", "channel"]

  schema = jsonencode([
    { name = "area_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "area"
    layer  = "staging"
  }
}
