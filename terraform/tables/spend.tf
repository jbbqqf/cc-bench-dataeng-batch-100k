# staging table for spend
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_spend" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "spend"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["spend_id", "source"]

  schema = jsonencode([
    { name = "spend_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "spend"
    layer  = "staging"
  }
}
