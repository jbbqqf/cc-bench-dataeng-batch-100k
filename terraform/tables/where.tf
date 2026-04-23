# staging table for where
# yuki: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_where" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "where"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["where_id", "source"]

  schema = jsonencode([
    { name = "where_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "where"
    layer  = "staging"
  }
}
