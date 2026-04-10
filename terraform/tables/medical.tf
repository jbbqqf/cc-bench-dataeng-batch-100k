# staging table for medical
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_medical" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "medical"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["medical_id", "country"]

  schema = jsonencode([
    { name = "medical_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "medical"
    layer  = "staging"
  }
}
