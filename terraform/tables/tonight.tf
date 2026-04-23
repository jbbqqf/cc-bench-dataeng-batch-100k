# staging table for tonight
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_tonight" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tonight"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["tonight_id", "country"]

  schema = jsonencode([
    { name = "tonight_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tonight"
    layer  = "staging"
  }
}
