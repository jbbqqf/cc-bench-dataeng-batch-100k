# staging table for here
# sofia: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_here" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "here"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["here_id", "category"]

  schema = jsonencode([
    { name = "here_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "here"
    layer  = "staging"
  }
}
