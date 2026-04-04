# staging table for less
# owolabi: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_less" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "less"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["less_id", "region"]

  schema = jsonencode([
    { name = "less_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "less"
    layer  = "staging"
  }
}
