# staging table for suffer
# tomasz: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_suffer" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "suffer"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["suffer_id", "country"]

  schema = jsonencode([
    { name = "suffer_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "suffer"
    layer  = "staging"
  }
}
