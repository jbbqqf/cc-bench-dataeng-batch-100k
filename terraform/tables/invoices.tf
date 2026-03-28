# staging table for invoices
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_invoices" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "invoices"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["invoices_id", "country"]

  schema = jsonencode([
    { name = "invoices_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "invoices"
    layer  = "staging"
  }
}
