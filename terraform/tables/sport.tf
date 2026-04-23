# staging table for sport
# tomasz: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_sport" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "sport"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["sport_id", "device"]

  schema = jsonencode([
    { name = "sport_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "sport"
    layer  = "staging"
  }
}
