# staging table for a
# marcus: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_a" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "a"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["a_id", "channel"]

  schema = jsonencode([
    { name = "a_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "a"
    layer  = "staging"
  }
}
