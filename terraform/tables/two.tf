# staging table for two
# yuki: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_two" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "two"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["two_id", "device"]

  schema = jsonencode([
    { name = "two_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "two"
    layer  = "staging"
  }
}
