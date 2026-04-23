# staging table for success
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_success" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "success"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["success_id", "device"]

  schema = jsonencode([
    { name = "success_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "success"
    layer  = "staging"
  }
}
