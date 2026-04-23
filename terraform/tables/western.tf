# staging table for western
# henrik: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_western" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "western"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["western_id", "channel"]

  schema = jsonencode([
    { name = "western_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "western"
    layer  = "staging"
  }
}
