# staging table for mouth
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_mouth" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "mouth"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["mouth_id", "channel"]

  schema = jsonencode([
    { name = "mouth_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "mouth"
    layer  = "staging"
  }
}
