# staging table for exactly
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_exactly" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "exactly"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["exactly_id", "source"]

  schema = jsonencode([
    { name = "exactly_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "exactly"
    layer  = "staging"
  }
}
