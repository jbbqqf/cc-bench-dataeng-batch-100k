# staging table for first
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_first" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "first"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["first_id", "device"]

  schema = jsonencode([
    { name = "first_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "first"
    layer  = "staging"
  }
}
