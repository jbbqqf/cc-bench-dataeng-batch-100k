# staging table for democrat
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_democrat" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "democrat"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["democrat_id", "device"]

  schema = jsonencode([
    { name = "democrat_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "democrat"
    layer  = "staging"
  }
}
