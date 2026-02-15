# staging table for body
# yuki: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_body" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "body"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["body_id", "country"]

  schema = jsonencode([
    { name = "body_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "body"
    layer  = "staging"
  }
}
