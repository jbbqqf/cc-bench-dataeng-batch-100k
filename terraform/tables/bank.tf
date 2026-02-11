# staging table for bank
# tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_bank" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "bank"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["bank_id", "channel"]

  schema = jsonencode([
    { name = "bank_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "bank"
    layer  = "staging"
  }
}
