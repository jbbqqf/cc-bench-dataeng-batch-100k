# staging table for third
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_third" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "third"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["third_id", "region"]

  schema = jsonencode([
    { name = "third_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "third"
    layer  = "staging"
  }
}
