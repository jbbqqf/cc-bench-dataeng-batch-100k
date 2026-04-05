# staging table for logistics
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_logistics" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "logistics"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["logistics_id", "region"]

  schema = jsonencode([
    { name = "logistics_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "logistics"
    layer  = "staging"
  }
}
