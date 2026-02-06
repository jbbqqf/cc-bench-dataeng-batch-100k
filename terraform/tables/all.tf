# staging table for all
# dana: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_all" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "all"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["all_id", "channel"]

  schema = jsonencode([
    { name = "all_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "all"
    layer  = "staging"
  }
}
