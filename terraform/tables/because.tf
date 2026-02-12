# staging table for because
# owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_because" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "because"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["because_id", "country"]

  schema = jsonencode([
    { name = "because_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "because"
    layer  = "staging"
  }
}
