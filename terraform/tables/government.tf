# staging table for government
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_government" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "government"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["government_id", "category"]

  schema = jsonencode([
    { name = "government_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "government"
    layer  = "staging"
  }
}
