# staging table for environmental
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_environmental" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "environmental"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["environmental_id", "channel"]

  schema = jsonencode([
    { name = "environmental_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "environmental"
    layer  = "staging"
  }
}
