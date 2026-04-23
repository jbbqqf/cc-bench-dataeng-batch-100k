# staging table for travel
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_travel" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "travel"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["travel_id", "source"]

  schema = jsonencode([
    { name = "travel_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "travel"
    layer  = "staging"
  }
}
