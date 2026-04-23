# staging table for support
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_support" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "support"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["support_id", "device"]

  schema = jsonencode([
    { name = "support_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "support"
    layer  = "staging"
  }
}
