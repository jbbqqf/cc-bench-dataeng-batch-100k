# staging table for realize
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_realize" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "realize"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["realize_id", "region"]

  schema = jsonencode([
    { name = "realize_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "realize"
    layer  = "staging"
  }
}
