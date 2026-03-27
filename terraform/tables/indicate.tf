# staging table for indicate
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_indicate" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "indicate"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["indicate_id", "channel"]

  schema = jsonencode([
    { name = "indicate_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "indicate"
    layer  = "staging"
  }
}
