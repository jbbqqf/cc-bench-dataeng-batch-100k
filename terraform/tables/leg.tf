# staging table for leg
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_leg" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "leg"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["leg_id", "segment"]

  schema = jsonencode([
    { name = "leg_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "leg"
    layer  = "staging"
  }
}
