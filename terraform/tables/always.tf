# staging table for always
# yuki: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_always" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "always"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["always_id", "channel"]

  schema = jsonencode([
    { name = "always_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "always"
    layer  = "staging"
  }
}
