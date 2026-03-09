# staging table for event
# henrik: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_event" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "event"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["event_id", "country"]

  schema = jsonencode([
    { name = "event_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "event"
    layer  = "staging"
  }
}
