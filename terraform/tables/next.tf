# staging table for next
# marcus: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_next" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "next"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["next_id", "category"]

  schema = jsonencode([
    { name = "next_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "next"
    layer  = "staging"
  }
}
