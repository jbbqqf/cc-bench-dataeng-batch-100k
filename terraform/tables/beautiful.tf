# staging table for beautiful
# tomasz: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_beautiful" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "beautiful"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["beautiful_id", "category"]

  schema = jsonencode([
    { name = "beautiful_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "beautiful"
    layer  = "staging"
  }
}
