# staging table for cultural
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_cultural" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cultural"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["cultural_id", "device"]

  schema = jsonencode([
    { name = "cultural_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cultural"
    layer  = "staging"
  }
}
