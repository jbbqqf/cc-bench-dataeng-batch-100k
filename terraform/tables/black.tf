# staging table for black
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_black" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "black"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["black_id", "segment"]

  schema = jsonencode([
    { name = "black_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "black"
    layer  = "staging"
  }
}
