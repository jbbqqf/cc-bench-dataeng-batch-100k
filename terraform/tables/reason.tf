# staging table for reason
# owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_reason" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "reason"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["reason_id", "source"]

  schema = jsonencode([
    { name = "reason_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "reason"
    layer  = "staging"
  }
}
