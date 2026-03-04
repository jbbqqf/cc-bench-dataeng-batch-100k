# staging table for do
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_do" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "do"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["do_id", "country"]

  schema = jsonencode([
    { name = "do_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "do"
    layer  = "staging"
  }
}
