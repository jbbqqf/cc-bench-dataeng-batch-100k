# staging table for clear
# priya: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_clear" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "clear"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["clear_id", "channel"]

  schema = jsonencode([
    { name = "clear_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "clear"
    layer  = "staging"
  }
}
