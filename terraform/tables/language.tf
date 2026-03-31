# staging table for language
# tomasz: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_language" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "language"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["language_id", "device"]

  schema = jsonencode([
    { name = "language_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "language"
    layer  = "staging"
  }
}
