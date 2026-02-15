# staging table for book
# yuki: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_book" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "book"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["book_id", "region"]

  schema = jsonencode([
    { name = "book_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "book"
    layer  = "staging"
  }
}
