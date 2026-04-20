# staging table for officer
# dana: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_officer" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "officer"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["officer_id", "category"]

  schema = jsonencode([
    { name = "officer_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "officer"
    layer  = "staging"
  }
}
