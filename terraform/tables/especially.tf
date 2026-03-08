# staging table for especially
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_especially" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "especially"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["especially_id", "channel"]

  schema = jsonencode([
    { name = "especially_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "especially"
    layer  = "staging"
  }
}
