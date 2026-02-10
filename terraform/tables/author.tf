# staging table for author
# yuki: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_author" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "author"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["author_id", "device"]

  schema = jsonencode([
    { name = "author_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "author"
    layer  = "staging"
  }
}
