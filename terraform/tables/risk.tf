# staging table for risk
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_risk" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "risk"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["risk_id", "region"]

  schema = jsonencode([
    { name = "risk_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "risk"
    layer  = "staging"
  }
}
