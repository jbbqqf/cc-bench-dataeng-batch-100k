# staging table for value
# dana: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_value" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "value"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["value_id", "source"]

  schema = jsonencode([
    { name = "value_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "value"
    layer  = "staging"
  }
}
