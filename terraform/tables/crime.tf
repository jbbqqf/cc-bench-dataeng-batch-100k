# staging table for crime
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_crime" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "crime"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["crime_id", "channel"]

  schema = jsonencode([
    { name = "crime_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "crime"
    layer  = "staging"
  }
}
