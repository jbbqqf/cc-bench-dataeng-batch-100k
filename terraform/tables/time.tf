# staging table for time
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_time" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "time"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["time_id", "category"]

  schema = jsonencode([
    { name = "time_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "time"
    layer  = "staging"
  }
}
