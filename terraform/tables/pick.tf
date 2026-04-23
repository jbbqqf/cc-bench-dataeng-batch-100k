# staging table for pick
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_pick" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "pick"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["pick_id", "segment"]

  schema = jsonencode([
    { name = "pick_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "pick"
    layer  = "staging"
  }
}
