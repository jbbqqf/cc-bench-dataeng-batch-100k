# staging table for home
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_home" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "home"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["home_id", "region"]

  schema = jsonencode([
    { name = "home_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "home"
    layer  = "staging"
  }
}
