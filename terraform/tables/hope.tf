# staging table for hope
# tomasz: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_hope" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hope"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["hope_id", "category"]

  schema = jsonencode([
    { name = "hope_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hope"
    layer  = "staging"
  }
}
