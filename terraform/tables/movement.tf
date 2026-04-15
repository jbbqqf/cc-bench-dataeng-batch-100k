# staging table for movement
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_movement" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "movement"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["movement_id", "device"]

  schema = jsonencode([
    { name = "movement_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "movement"
    layer  = "staging"
  }
}
