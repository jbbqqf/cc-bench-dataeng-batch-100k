# staging table for half
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_half" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "half"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["half_id", "segment"]

  schema = jsonencode([
    { name = "half_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "half"
    layer  = "staging"
  }
}
