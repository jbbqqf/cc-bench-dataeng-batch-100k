# staging table for establish
# yuki: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_establish" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "establish"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["establish_id", "region"]

  schema = jsonencode([
    { name = "establish_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "establish"
    layer  = "staging"
  }
}
