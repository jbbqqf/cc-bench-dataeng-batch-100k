# staging table for source
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_source" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "source"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["source_id", "segment"]

  schema = jsonencode([
    { name = "source_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "source"
    layer  = "staging"
  }
}
