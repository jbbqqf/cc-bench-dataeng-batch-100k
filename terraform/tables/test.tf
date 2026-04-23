# staging table for test
# yuki: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_test" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "test"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["test_id", "region"]

  schema = jsonencode([
    { name = "test_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "test"
    layer  = "staging"
  }
}
