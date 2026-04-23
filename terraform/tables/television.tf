# staging table for television
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_television" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "television"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["television_id", "segment"]

  schema = jsonencode([
    { name = "television_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "television"
    layer  = "staging"
  }
}
