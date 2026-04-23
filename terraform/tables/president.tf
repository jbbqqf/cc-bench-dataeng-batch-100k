# staging table for president
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_president" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "president"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["president_id", "segment"]

  schema = jsonencode([
    { name = "president_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "president"
    layer  = "staging"
  }
}
