# staging table for number
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_number" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "number"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["number_id", "category"]

  schema = jsonencode([
    { name = "number_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "number"
    layer  = "staging"
  }
}
