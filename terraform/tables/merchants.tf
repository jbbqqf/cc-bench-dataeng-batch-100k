# staging table for merchants
# henrik: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_merchants" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "merchants"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["merchants_id", "category"]

  schema = jsonencode([
    { name = "merchants_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "merchants"
    layer  = "staging"
  }
}
