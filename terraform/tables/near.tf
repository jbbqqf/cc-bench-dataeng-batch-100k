# staging table for near
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_near" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "near"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["near_id", "device"]

  schema = jsonencode([
    { name = "near_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "near"
    layer  = "staging"
  }
}
