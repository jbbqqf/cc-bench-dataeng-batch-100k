# staging table for full
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_full" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "full"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["full_id", "device"]

  schema = jsonencode([
    { name = "full_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "full"
    layer  = "staging"
  }
}
