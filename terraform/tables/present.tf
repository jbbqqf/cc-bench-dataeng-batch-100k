# staging table for present
# priya: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_present" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "present"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["present_id", "channel"]

  schema = jsonencode([
    { name = "present_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "present"
    layer  = "staging"
  }
}
