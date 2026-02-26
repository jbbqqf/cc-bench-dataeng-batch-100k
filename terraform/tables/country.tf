# staging table for country
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_country" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "country"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["country_id", "country"]

  schema = jsonencode([
    { name = "country_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "country"
    layer  = "staging"
  }
}
