# staging table for whatever
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_whatever" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "whatever"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["whatever_id", "category"]

  schema = jsonencode([
    { name = "whatever_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "whatever"
    layer  = "staging"
  }
}
