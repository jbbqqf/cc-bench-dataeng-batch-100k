# staging table for civil
# sofia: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_civil" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "civil"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["civil_id", "country"]

  schema = jsonencode([
    { name = "civil_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "civil"
    layer  = "staging"
  }
}
