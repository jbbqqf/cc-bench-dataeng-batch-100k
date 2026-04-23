# staging table for unit
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_unit" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "unit"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["unit_id", "source"]

  schema = jsonencode([
    { name = "unit_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "unit"
    layer  = "staging"
  }
}
