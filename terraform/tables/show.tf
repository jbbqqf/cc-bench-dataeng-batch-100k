# staging table for show
# dana: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_show" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "show"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["show_id", "channel"]

  schema = jsonencode([
    { name = "show_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "show"
    layer  = "staging"
  }
}
