# staging table for result
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_result" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "result"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["result_id", "source"]

  schema = jsonencode([
    { name = "result_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "result"
    layer  = "staging"
  }
}
