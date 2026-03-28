# staging table for instead
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_instead" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "instead"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["instead_id", "region"]

  schema = jsonencode([
    { name = "instead_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "instead"
    layer  = "staging"
  }
}
