# staging table for air
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_air" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "air"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["air_id", "segment"]

  schema = jsonencode([
    { name = "air_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "air"
    layer  = "staging"
  }
}
