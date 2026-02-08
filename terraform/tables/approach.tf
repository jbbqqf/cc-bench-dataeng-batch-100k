# staging table for approach
# dana: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_approach" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "approach"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["approach_id", "segment"]

  schema = jsonencode([
    { name = "approach_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "approach"
    layer  = "staging"
  }
}
