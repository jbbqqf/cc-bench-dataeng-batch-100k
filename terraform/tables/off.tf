# staging table for off
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_off" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "off"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["off_id", "device"]

  schema = jsonencode([
    { name = "off_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "off"
    layer  = "staging"
  }
}
