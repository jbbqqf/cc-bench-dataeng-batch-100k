# staging table for least
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_least" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "least"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["least_id", "category"]

  schema = jsonencode([
    { name = "least_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "least"
    layer  = "staging"
  }
}
