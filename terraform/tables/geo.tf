# staging table for geo
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_geo" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "geo"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["geo_id", "region"]

  schema = jsonencode([
    { name = "geo_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "geo"
    layer  = "staging"
  }
}
