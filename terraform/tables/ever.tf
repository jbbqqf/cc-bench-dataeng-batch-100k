# staging table for ever
# dana: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_ever" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ever"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["ever_id", "source"]

  schema = jsonencode([
    { name = "ever_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ever"
    layer  = "staging"
  }
}
