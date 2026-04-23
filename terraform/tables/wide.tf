# staging table for wide
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_wide" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "wide"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["wide_id", "category"]

  schema = jsonencode([
    { name = "wide_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "wide"
    layer  = "staging"
  }
}
