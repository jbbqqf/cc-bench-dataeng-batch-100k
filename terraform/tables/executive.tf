# staging table for executive
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_executive" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "executive"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["executive_id", "segment"]

  schema = jsonencode([
    { name = "executive_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "executive"
    layer  = "staging"
  }
}
