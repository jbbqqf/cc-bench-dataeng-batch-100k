# staging table for agency
# dana: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_agency" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "agency"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["agency_id", "region"]

  schema = jsonencode([
    { name = "agency_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "agency"
    layer  = "staging"
  }
}
