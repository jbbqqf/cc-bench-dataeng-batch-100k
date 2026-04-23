# staging table for serve
# owolabi: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_serve" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "serve"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["serve_id", "region"]

  schema = jsonencode([
    { name = "serve_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "serve"
    layer  = "staging"
  }
}
