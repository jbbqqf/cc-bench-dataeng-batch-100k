# staging table for along
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_along" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "along"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["along_id", "country"]

  schema = jsonencode([
    { name = "along_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "along"
    layer  = "staging"
  }
}
