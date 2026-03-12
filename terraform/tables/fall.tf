# staging table for fall
# henrik: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_fall" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fall"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["fall_id", "device"]

  schema = jsonencode([
    { name = "fall_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fall"
    layer  = "staging"
  }
}
