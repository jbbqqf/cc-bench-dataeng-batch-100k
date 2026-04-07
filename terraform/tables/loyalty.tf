# staging table for loyalty
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_loyalty" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "loyalty"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["loyalty_id", "source"]

  schema = jsonencode([
    { name = "loyalty_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "loyalty"
    layer  = "staging"
  }
}
