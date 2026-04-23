# staging table for too
# owolabi: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_too" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "too"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["too_id", "channel"]

  schema = jsonencode([
    { name = "too_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "too"
    layer  = "staging"
  }
}
