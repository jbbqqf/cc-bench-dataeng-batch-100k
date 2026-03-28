# staging table for international
# yuki: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_international" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "international"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["international_id", "country"]

  schema = jsonencode([
    { name = "international_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "international"
    layer  = "staging"
  }
}
