# staging table for fraud
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_fraud" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fraud"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["fraud_id", "segment"]

  schema = jsonencode([
    { name = "fraud_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fraud"
    layer  = "staging"
  }
}
