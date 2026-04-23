# staging table for view
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_view" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "view"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["view_id", "device"]

  schema = jsonencode([
    { name = "view_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "view"
    layer  = "staging"
  }
}
