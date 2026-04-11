# staging table for meeting
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_meeting" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "meeting"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["meeting_id", "country"]

  schema = jsonencode([
    { name = "meeting_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "meeting"
    layer  = "staging"
  }
}
