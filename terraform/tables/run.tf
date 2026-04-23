# staging table for run
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_run" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "run"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["run_id", "category"]

  schema = jsonencode([
    { name = "run_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "run"
    layer  = "staging"
  }
}
