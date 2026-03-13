# staging table for feeling
# marcus: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_feeling" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "feeling"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["feeling_id", "source"]

  schema = jsonencode([
    { name = "feeling_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "feeling"
    layer  = "staging"
  }
}
