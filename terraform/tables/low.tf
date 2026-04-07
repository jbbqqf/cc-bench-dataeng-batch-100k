# staging table for low
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_low" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "low"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["low_id", "segment"]

  schema = jsonencode([
    { name = "low_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "low"
    layer  = "staging"
  }
}
