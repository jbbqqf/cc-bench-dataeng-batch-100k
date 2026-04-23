# staging table for situation
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_situation" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "situation"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["situation_id", "source"]

  schema = jsonencode([
    { name = "situation_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "situation"
    layer  = "staging"
  }
}
