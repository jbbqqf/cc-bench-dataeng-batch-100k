# staging table for look
# henrik: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_look" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "look"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["look_id", "device"]

  schema = jsonencode([
    { name = "look_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "look"
    layer  = "staging"
  }
}
