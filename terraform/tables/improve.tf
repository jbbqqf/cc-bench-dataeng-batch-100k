# staging table for improve
# marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_improve" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "improve"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["improve_id", "country"]

  schema = jsonencode([
    { name = "improve_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "improve"
    layer  = "staging"
  }
}
