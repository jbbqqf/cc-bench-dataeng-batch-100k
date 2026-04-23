# staging table for throw
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_throw" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "throw"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["throw_id", "device"]

  schema = jsonencode([
    { name = "throw_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "throw"
    layer  = "staging"
  }
}
