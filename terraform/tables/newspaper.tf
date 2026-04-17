# staging table for newspaper
# tomasz: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_newspaper" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "newspaper"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["newspaper_id", "source"]

  schema = jsonencode([
    { name = "newspaper_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "newspaper"
    layer  = "staging"
  }
}
