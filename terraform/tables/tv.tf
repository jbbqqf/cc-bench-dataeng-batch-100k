# staging table for tv
# yuki: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_tv" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "tv"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["tv_id", "country"]

  schema = jsonencode([
    { name = "tv_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "tv"
    layer  = "staging"
  }
}
