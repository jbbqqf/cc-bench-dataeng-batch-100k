# staging table for quickly
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_quickly" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "quickly"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["quickly_id", "category"]

  schema = jsonencode([
    { name = "quickly_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "quickly"
    layer  = "staging"
  }
}
