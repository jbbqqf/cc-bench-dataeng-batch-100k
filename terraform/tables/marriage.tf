# staging table for marriage
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_marriage" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "marriage"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["marriage_id", "region"]

  schema = jsonencode([
    { name = "marriage_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "marriage"
    layer  = "staging"
  }
}
