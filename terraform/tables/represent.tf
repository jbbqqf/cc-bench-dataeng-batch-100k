# staging table for represent
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_represent" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "represent"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["represent_id", "region"]

  schema = jsonencode([
    { name = "represent_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "represent"
    layer  = "staging"
  }
}
