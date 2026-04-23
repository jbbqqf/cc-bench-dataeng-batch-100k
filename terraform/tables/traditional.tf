# staging table for traditional
# marcus: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_traditional" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "traditional"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["traditional_id", "channel"]

  schema = jsonencode([
    { name = "traditional_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "traditional"
    layer  = "staging"
  }
}
