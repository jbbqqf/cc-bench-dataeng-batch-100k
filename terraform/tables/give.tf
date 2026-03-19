# staging table for give
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_give" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "give"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["give_id", "region"]

  schema = jsonencode([
    { name = "give_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "give"
    layer  = "staging"
  }
}
