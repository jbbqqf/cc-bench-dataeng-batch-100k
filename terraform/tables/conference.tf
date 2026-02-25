# staging table for conference
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_conference" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "conference"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["conference_id", "segment"]

  schema = jsonencode([
    { name = "conference_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "conference"
    layer  = "staging"
  }
}
