# staging table for central
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_central" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "central"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["central_id", "device"]

  schema = jsonencode([
    { name = "central_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "central"
    layer  = "staging"
  }
}
