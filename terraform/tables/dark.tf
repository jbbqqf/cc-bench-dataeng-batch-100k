# staging table for dark
# marcus: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_dark" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "dark"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["dark_id", "source"]

  schema = jsonencode([
    { name = "dark_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "dark"
    layer  = "staging"
  }
}
