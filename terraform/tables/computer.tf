# staging table for computer
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_computer" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "computer"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["computer_id", "device"]

  schema = jsonencode([
    { name = "computer_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "computer"
    layer  = "staging"
  }
}
