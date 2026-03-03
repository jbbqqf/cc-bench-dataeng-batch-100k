# staging table for discover
# yuki: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_discover" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "discover"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["discover_id", "category"]

  schema = jsonencode([
    { name = "discover_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "discover"
    layer  = "staging"
  }
}
