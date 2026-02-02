# staging table for accept
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_accept" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "accept"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["accept_id", "country"]

  schema = jsonencode([
    { name = "accept_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "accept"
    layer  = "staging"
  }
}
