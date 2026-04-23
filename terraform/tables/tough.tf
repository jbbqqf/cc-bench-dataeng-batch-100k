# staging table for tough
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_tough" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tough"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["tough_id", "device"]

  schema = jsonencode([
    { name = "tough_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tough"
    layer  = "staging"
  }
}
