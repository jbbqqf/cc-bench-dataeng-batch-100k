# staging table for open
# marcus: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_open" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "open"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["open_id", "country"]

  schema = jsonencode([
    { name = "open_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "open"
    layer  = "staging"
  }
}
