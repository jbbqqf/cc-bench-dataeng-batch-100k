# staging table for peace
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_peace" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "peace"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["peace_id", "segment"]

  schema = jsonencode([
    { name = "peace_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "peace"
    layer  = "staging"
  }
}
