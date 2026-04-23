# staging table for popular
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_popular" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "popular"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["popular_id", "country"]

  schema = jsonencode([
    { name = "popular_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "popular"
    layer  = "staging"
  }
}
