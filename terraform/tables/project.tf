# staging table for project
# tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_project" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "project"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["project_id", "region"]

  schema = jsonencode([
    { name = "project_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "project"
    layer  = "staging"
  }
}
