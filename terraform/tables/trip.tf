# staging table for trip
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_trip" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "trip"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["trip_id", "region"]

  schema = jsonencode([
    { name = "trip_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "trip"
    layer  = "staging"
  }
}
