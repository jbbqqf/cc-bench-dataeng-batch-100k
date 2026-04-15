# staging table for mr
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_mr" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "mr"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["mr_id", "category"]

  schema = jsonencode([
    { name = "mr_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "mr"
    layer  = "staging"
  }
}
