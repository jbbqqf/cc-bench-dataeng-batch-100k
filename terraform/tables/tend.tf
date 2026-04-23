# staging table for tend
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_tend" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tend"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["tend_id", "segment"]

  schema = jsonencode([
    { name = "tend_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tend"
    layer  = "staging"
  }
}
