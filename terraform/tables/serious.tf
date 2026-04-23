# staging table for serious
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_serious" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "serious"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["serious_id", "segment"]

  schema = jsonencode([
    { name = "serious_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "serious"
    layer  = "staging"
  }
}
