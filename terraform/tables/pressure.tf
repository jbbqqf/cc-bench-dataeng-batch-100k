# staging table for pressure
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_pressure" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "pressure"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["pressure_id", "source"]

  schema = jsonencode([
    { name = "pressure_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "pressure"
    layer  = "staging"
  }
}
