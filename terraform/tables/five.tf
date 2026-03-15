# staging table for five
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_five" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "five"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["five_id", "category"]

  schema = jsonencode([
    { name = "five_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "five"
    layer  = "staging"
  }
}
