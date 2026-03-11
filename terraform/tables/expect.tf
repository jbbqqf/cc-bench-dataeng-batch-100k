# staging table for expect
# sofia: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_expect" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "expect"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["expect_id", "channel"]

  schema = jsonencode([
    { name = "expect_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "expect"
    layer  = "staging"
  }
}
