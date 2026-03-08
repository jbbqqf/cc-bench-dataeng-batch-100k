# staging table for entire
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_entire" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "entire"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["entire_id", "region"]

  schema = jsonencode([
    { name = "entire_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "entire"
    layer  = "staging"
  }
}
