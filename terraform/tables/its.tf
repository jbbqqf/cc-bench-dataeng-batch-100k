# staging table for its
# yuki: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_its" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "its"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["its_id", "region"]

  schema = jsonencode([
    { name = "its_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "its"
    layer  = "staging"
  }
}
