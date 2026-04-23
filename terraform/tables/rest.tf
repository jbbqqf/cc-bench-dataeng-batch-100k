# staging table for rest
# yuki: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_rest" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "rest"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["rest_id", "category"]

  schema = jsonencode([
    { name = "rest_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "rest"
    layer  = "staging"
  }
}
