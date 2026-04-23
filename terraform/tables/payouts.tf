# staging table for payouts
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_payouts" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "payouts"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["payouts_id", "source"]

  schema = jsonencode([
    { name = "payouts_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "payouts"
    layer  = "staging"
  }
}
