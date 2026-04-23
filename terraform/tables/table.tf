# staging table for table
# yuki: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_table" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "table"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["table_id", "channel"]

  schema = jsonencode([
    { name = "table_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "table"
    layer  = "staging"
  }
}
