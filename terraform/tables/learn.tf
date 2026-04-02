# staging table for learn
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_learn" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "learn"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["learn_id", "segment"]

  schema = jsonencode([
    { name = "learn_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "learn"
    layer  = "staging"
  }
}
