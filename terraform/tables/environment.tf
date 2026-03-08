# staging table for environment
# marcus: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_environment" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "environment"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["environment_id", "channel"]

  schema = jsonencode([
    { name = "environment_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "environment"
    layer  = "staging"
  }
}
