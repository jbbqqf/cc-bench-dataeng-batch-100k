# staging table for democratic
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_democratic" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "democratic"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["democratic_id", "country"]

  schema = jsonencode([
    { name = "democratic_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "democratic"
    layer  = "staging"
  }
}
