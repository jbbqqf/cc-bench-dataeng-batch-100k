# staging table for mean
# marcus: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_mean" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "mean"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["mean_id", "source"]

  schema = jsonencode([
    { name = "mean_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "mean"
    layer  = "staging"
  }
}
