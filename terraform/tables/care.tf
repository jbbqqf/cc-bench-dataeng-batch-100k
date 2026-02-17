# staging table for care
# dana: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_care" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "care"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["care_id", "segment"]

  schema = jsonencode([
    { name = "care_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "care"
    layer  = "staging"
  }
}
