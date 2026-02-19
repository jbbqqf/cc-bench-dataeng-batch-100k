# staging table for catch
# tomasz: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_catch" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "catch"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["catch_id", "channel"]

  schema = jsonencode([
    { name = "catch_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "catch"
    layer  = "staging"
  }
}
