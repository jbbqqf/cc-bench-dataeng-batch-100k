# staging table for quite
# yuki: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_quite" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "quite"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["quite_id", "country"]

  schema = jsonencode([
    { name = "quite_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "quite"
    layer  = "staging"
  }
}
