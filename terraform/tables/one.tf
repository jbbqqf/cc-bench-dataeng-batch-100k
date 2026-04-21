# staging table for one
# sofia: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_one" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "one"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["one_id", "segment"]

  schema = jsonencode([
    { name = "one_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "one"
    layer  = "staging"
  }
}
