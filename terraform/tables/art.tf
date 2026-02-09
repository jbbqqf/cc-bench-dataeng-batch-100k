# staging table for art
# marcus: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_art" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "art"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["art_id", "source"]

  schema = jsonencode([
    { name = "art_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "art"
    layer  = "staging"
  }
}
