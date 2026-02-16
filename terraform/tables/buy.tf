# staging table for buy
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_buy" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "buy"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["buy_id", "region"]

  schema = jsonencode([
    { name = "buy_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "buy"
    layer  = "staging"
  }
}
