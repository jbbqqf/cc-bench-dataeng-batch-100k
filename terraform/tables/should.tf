# staging table for should
# henrik: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_should" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "should"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["should_id", "country"]

  schema = jsonencode([
    { name = "should_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "should"
    layer  = "staging"
  }
}
