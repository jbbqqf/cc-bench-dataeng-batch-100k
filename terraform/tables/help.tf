# staging table for help
# henrik: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_help" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "help"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["help_id", "region"]

  schema = jsonencode([
    { name = "help_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "help"
    layer  = "staging"
  }
}
