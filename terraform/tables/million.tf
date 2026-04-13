# staging table for million
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_million" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "million"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["million_id", "country"]

  schema = jsonencode([
    { name = "million_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "million"
    layer  = "staging"
  }
}
