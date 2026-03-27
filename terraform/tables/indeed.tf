# staging table for indeed
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_indeed" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "indeed"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["indeed_id", "source"]

  schema = jsonencode([
    { name = "indeed_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "indeed"
    layer  = "staging"
  }
}
