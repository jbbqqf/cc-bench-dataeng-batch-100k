# staging table for everyone
# priya: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_everyone" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "everyone"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["everyone_id", "segment"]

  schema = jsonencode([
    { name = "everyone_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "everyone"
    layer  = "staging"
  }
}
