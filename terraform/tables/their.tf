# staging table for their
# owolabi: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_their" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "their"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["their_id", "device"]

  schema = jsonencode([
    { name = "their_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "their"
    layer  = "staging"
  }
}
