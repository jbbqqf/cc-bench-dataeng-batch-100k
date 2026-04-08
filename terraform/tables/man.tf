# staging table for man
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_man" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "man"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["man_id", "source"]

  schema = jsonencode([
    { name = "man_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "man"
    layer  = "staging"
  }
}
