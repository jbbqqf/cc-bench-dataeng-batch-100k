# staging table for money
# henrik: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_money" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "money"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["money_id", "region"]

  schema = jsonencode([
    { name = "money_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "money"
    layer  = "staging"
  }
}
