# staging table for you
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_you" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "you"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["you_id", "segment"]

  schema = jsonencode([
    { name = "you_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "you"
    layer  = "staging"
  }
}
