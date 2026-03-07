# staging table for enough
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_enough" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "enough"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["enough_id", "channel"]

  schema = jsonencode([
    { name = "enough_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "enough"
    layer  = "staging"
  }
}
