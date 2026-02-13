# staging table for big
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_big" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "big"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["big_id", "country"]

  schema = jsonencode([
    { name = "big_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "big"
    layer  = "staging"
  }
}
