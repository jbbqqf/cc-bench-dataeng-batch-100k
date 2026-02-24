# staging table for compare
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_compare" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "compare"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["compare_id", "segment"]

  schema = jsonencode([
    { name = "compare_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "compare"
    layer  = "staging"
  }
}
