# staging table for line
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_line" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "line"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["line_id", "segment"]

  schema = jsonencode([
    { name = "line_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "line"
    layer  = "staging"
  }
}
