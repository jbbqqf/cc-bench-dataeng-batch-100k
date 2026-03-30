# staging table for kitchen
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_kitchen" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "kitchen"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["kitchen_id", "source"]

  schema = jsonencode([
    { name = "kitchen_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "kitchen"
    layer  = "staging"
  }
}
