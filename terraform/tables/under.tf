# staging table for under
# sofia: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_under" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "under"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["under_id", "region"]

  schema = jsonencode([
    { name = "under_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "under"
    layer  = "staging"
  }
}
