# staging table for maybe
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_maybe" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "maybe"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["maybe_id", "category"]

  schema = jsonencode([
    { name = "maybe_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "maybe"
    layer  = "staging"
  }
}
