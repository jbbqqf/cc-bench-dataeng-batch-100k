# staging table for deep
# henrik: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_deep" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "deep"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["deep_id", "segment"]

  schema = jsonencode([
    { name = "deep_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "deep"
    layer  = "staging"
  }
}
