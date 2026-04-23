# staging table for son
# owolabi: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_son" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "son"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["son_id", "category"]

  schema = jsonencode([
    { name = "son_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "son"
    layer  = "staging"
  }
}
