# staging table for technology
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_technology" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "technology"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["technology_id", "segment"]

  schema = jsonencode([
    { name = "technology_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "technology"
    layer  = "staging"
  }
}
