# staging table for window
# owolabi: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_window" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "window"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["window_id", "channel"]

  schema = jsonencode([
    { name = "window_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "window"
    layer  = "staging"
  }
}
