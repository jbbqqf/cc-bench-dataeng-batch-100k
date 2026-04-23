# staging table for partner
# priya: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_partner" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "partner"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["partner_id", "channel"]

  schema = jsonencode([
    { name = "partner_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "partner"
    layer  = "staging"
  }
}
