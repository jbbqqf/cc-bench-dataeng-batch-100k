# staging table for let
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_let" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "let"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["let_id", "segment"]

  schema = jsonencode([
    { name = "let_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "let"
    layer  = "staging"
  }
}
