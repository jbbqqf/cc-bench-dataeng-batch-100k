# staging table for office
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_office" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "office"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["office_id", "channel"]

  schema = jsonencode([
    { name = "office_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "office"
    layer  = "staging"
  }
}
