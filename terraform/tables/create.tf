# staging table for create
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_create" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "create"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["create_id", "category"]

  schema = jsonencode([
    { name = "create_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "create"
    layer  = "staging"
  }
}
