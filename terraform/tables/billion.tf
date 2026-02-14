# staging table for billion
# owolabi: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_billion" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "billion"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["billion_id", "segment"]

  schema = jsonencode([
    { name = "billion_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "billion"
    layer  = "staging"
  }
}
