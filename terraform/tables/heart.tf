# staging table for heart
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_heart" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "heart"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["heart_id", "source"]

  schema = jsonencode([
    { name = "heart_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "heart"
    layer  = "staging"
  }
}
