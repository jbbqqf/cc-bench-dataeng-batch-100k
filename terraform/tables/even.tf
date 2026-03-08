# staging table for even
# tomasz: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_even" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "even"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["even_id", "category"]

  schema = jsonencode([
    { name = "even_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "even"
    layer  = "staging"
  }
}
