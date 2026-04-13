# staging table for mind
# sofia: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_mind" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "mind"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["mind_id", "segment"]

  schema = jsonencode([
    { name = "mind_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "mind"
    layer  = "staging"
  }
}
