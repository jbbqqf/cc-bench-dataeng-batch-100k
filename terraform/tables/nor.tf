# staging table for nor
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_nor" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "nor"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["nor_id", "region"]

  schema = jsonencode([
    { name = "nor_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "nor"
    layer  = "staging"
  }
}
