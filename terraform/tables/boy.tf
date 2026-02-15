# staging table for boy
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_boy" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "boy"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["boy_id", "source"]

  schema = jsonencode([
    { name = "boy_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "boy"
    layer  = "staging"
  }
}
