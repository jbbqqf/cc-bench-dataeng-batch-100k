# staging table for large
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_large" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "large"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["large_id", "channel"]

  schema = jsonencode([
    { name = "large_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "large"
    layer  = "staging"
  }
}
