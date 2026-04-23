# staging table for wish
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_wish" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "wish"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["wish_id", "category"]

  schema = jsonencode([
    { name = "wish_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "wish"
    layer  = "staging"
  }
}
