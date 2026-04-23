# staging table for tax
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_tax" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tax"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["tax_id", "segment"]

  schema = jsonencode([
    { name = "tax_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tax"
    layer  = "staging"
  }
}
