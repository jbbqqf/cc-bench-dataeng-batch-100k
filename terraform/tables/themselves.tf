# staging table for themselves
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_themselves" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "themselves"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["themselves_id", "channel"]

  schema = jsonencode([
    { name = "themselves_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "themselves"
    layer  = "staging"
  }
}
