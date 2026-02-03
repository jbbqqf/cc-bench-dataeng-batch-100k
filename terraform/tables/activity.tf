# staging table for activity
# marcus: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_activity" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "activity"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["activity_id", "category"]

  schema = jsonencode([
    { name = "activity_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "activity"
    layer  = "staging"
  }
}
