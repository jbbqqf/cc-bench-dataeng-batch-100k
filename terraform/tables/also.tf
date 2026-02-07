# staging table for also
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_also" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "also"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["also_id", "country"]

  schema = jsonencode([
    { name = "also_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "also"
    layer  = "staging"
  }
}
