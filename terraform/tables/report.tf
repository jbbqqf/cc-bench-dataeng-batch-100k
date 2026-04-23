# staging table for report
# tomasz: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_report" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "report"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["report_id", "source"]

  schema = jsonencode([
    { name = "report_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "report"
    layer  = "staging"
  }
}
