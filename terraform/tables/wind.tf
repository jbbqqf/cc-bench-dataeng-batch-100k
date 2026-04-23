# staging table for wind
# dana: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_wind" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "wind"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["wind_id", "segment"]

  schema = jsonencode([
    { name = "wind_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "wind"
    layer  = "staging"
  }
}
