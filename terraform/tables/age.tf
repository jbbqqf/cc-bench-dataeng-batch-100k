# staging table for age
# priya: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_age" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "age"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["age_id", "source"]

  schema = jsonencode([
    { name = "age_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "age"
    layer  = "staging"
  }
}
