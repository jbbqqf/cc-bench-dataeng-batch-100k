# staging table for later
# yuki: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_later" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "later"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["later_id", "country"]

  schema = jsonencode([
    { name = "later_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "later"
    layer  = "staging"
  }
}
