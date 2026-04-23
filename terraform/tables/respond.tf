# staging table for respond
# marcus: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_respond" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "respond"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["respond_id", "channel"]

  schema = jsonencode([
    { name = "respond_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "respond"
    layer  = "staging"
  }
}
