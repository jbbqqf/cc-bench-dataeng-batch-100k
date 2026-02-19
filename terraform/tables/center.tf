# staging table for center
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_center" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "center"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["center_id", "country"]

  schema = jsonencode([
    { name = "center_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "center"
    layer  = "staging"
  }
}
