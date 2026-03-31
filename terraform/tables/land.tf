# staging table for land
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_land" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "land"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["land_id", "country"]

  schema = jsonencode([
    { name = "land_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "land"
    layer  = "staging"
  }
}
