# staging table for every
# owolabi: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_every" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "every"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["every_id", "source"]

  schema = jsonencode([
    { name = "every_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "every"
    layer  = "staging"
  }
}
