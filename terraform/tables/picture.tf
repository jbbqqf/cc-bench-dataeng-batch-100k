# staging table for picture
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_picture" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "picture"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["picture_id", "source"]

  schema = jsonencode([
    { name = "picture_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "picture"
    layer  = "staging"
  }
}
