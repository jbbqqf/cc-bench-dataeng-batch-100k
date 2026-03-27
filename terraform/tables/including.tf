# staging table for including
# yuki: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_including" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "including"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["including_id", "channel"]

  schema = jsonencode([
    { name = "including_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "including"
    layer  = "staging"
  }
}
