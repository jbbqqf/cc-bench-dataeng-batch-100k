# staging table for claim
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_claim" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "claim"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["claim_id", "country"]

  schema = jsonencode([
    { name = "claim_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "claim"
    layer  = "staging"
  }
}
