# staging table for painting
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_painting" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "painting"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["painting_id", "category"]

  schema = jsonencode([
    { name = "painting_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "painting"
    layer  = "staging"
  }
}
