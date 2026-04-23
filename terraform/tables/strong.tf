# staging table for strong
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_strong" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "strong"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["strong_id", "device"]

  schema = jsonencode([
    { name = "strong_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "strong"
    layer  = "staging"
  }
}
