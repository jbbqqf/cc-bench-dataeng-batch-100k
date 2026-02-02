# staging table for above
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_above" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "above"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["above_id", "channel"]

  schema = jsonencode([
    { name = "above_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "above"
    layer  = "staging"
  }
}
