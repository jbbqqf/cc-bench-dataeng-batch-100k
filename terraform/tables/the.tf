# staging table for the
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_the" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "the"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["the_id", "country"]

  schema = jsonencode([
    { name = "the_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "the"
    layer  = "staging"
  }
}
