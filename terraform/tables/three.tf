# staging table for three
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_three" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "three"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["three_id", "category"]

  schema = jsonencode([
    { name = "three_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "three"
    layer  = "staging"
  }
}
