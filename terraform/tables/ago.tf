# staging table for ago
# sofia: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_ago" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ago"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["ago_id", "source"]

  schema = jsonencode([
    { name = "ago_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ago"
    layer  = "staging"
  }
}
