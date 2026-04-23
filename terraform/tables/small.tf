# staging table for small
# marcus: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_small" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "small"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["small_id", "device"]

  schema = jsonencode([
    { name = "small_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "small"
    layer  = "staging"
  }
}
