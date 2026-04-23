# staging table for pattern
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_pattern" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "pattern"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["pattern_id", "segment"]

  schema = jsonencode([
    { name = "pattern_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "pattern"
    layer  = "staging"
  }
}
