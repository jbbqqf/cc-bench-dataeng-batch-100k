# staging table for away
# sofia: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_away" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "away"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["away_id", "category"]

  schema = jsonencode([
    { name = "away_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "away"
    layer  = "staging"
  }
}
