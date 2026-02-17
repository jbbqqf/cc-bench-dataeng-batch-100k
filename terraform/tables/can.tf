# staging table for can
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_can" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "can"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["can_id", "channel"]

  schema = jsonencode([
    { name = "can_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "can"
    layer  = "staging"
  }
}
