# staging table for left
# marcus: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_left" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "left"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["left_id", "category"]

  schema = jsonencode([
    { name = "left_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "left"
    layer  = "staging"
  }
}
