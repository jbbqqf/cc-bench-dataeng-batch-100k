# staging table for suddenly
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_suddenly" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "suddenly"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["suddenly_id", "segment"]

  schema = jsonencode([
    { name = "suddenly_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "suddenly"
    layer  = "staging"
  }
}
