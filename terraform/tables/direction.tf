# staging table for direction
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_direction" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "direction"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["direction_id", "channel"]

  schema = jsonencode([
    { name = "direction_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "direction"
    layer  = "staging"
  }
}
