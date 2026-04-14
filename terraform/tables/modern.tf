# staging table for modern
# tomasz: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_modern" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "modern"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["modern_id", "channel"]

  schema = jsonencode([
    { name = "modern_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "modern"
    layer  = "staging"
  }
}
