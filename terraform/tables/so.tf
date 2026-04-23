# staging table for so
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_so" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "so"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["so_id", "category"]

  schema = jsonencode([
    { name = "so_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "so"
    layer  = "staging"
  }
}
