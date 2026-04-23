# staging table for step
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_step" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "step"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["step_id", "source"]

  schema = jsonencode([
    { name = "step_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "step"
    layer  = "staging"
  }
}
