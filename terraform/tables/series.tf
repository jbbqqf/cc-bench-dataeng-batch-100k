# staging table for series
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_series" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "series"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["series_id", "device"]

  schema = jsonencode([
    { name = "series_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "series"
    layer  = "staging"
  }
}
