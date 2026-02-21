# staging table for check
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_check" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "check"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["check_id", "source"]

  schema = jsonencode([
    { name = "check_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "check"
    layer  = "staging"
  }
}
