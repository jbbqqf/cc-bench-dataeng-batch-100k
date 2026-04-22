# staging table for outside
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_outside" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "outside"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["outside_id", "device"]

  schema = jsonencode([
    { name = "outside_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "outside"
    layer  = "staging"
  }
}
