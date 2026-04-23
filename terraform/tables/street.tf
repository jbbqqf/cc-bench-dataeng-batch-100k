# staging table for street
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_street" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "street"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["street_id", "channel"]

  schema = jsonencode([
    { name = "street_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "street"
    layer  = "staging"
  }
}
