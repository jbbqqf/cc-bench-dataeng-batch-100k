# staging table for little
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_little" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "little"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["little_id", "source"]

  schema = jsonencode([
    { name = "little_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "little"
    layer  = "staging"
  }
}
