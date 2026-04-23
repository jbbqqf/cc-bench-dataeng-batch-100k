# staging table for usually
# sofia: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_usually" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "usually"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["usually_id", "channel"]

  schema = jsonencode([
    { name = "usually_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "usually"
    layer  = "staging"
  }
}
