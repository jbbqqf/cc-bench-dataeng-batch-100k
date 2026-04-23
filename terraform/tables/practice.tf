# staging table for practice
# tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_practice" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "practice"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["practice_id", "country"]

  schema = jsonencode([
    { name = "practice_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "practice"
    layer  = "staging"
  }
}
