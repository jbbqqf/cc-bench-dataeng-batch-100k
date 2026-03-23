# staging table for hit
# tomasz: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_hit" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hit"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["hit_id", "country"]

  schema = jsonencode([
    { name = "hit_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hit"
    layer  = "staging"
  }
}
