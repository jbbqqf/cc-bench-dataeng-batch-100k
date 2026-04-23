# staging table for use
# owolabi: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_use" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "use"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["use_id", "segment"]

  schema = jsonencode([
    { name = "use_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "use"
    layer  = "staging"
  }
}
