# staging table for color
# priya: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_color" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "color"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["color_id", "channel"]

  schema = jsonencode([
    { name = "color_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "color"
    layer  = "staging"
  }
}
