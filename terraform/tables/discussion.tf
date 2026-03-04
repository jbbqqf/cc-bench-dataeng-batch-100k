# staging table for discussion
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_discussion" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "discussion"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["discussion_id", "segment"]

  schema = jsonencode([
    { name = "discussion_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "discussion"
    layer  = "staging"
  }
}
