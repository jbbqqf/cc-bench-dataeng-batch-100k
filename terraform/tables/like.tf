# staging table for like
# tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_like" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "like"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["like_id", "region"]

  schema = jsonencode([
    { name = "like_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "like"
    layer  = "staging"
  }
}
