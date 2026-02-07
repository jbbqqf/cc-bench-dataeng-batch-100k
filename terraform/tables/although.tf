# staging table for although
# tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_although" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "although"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["although_id", "country"]

  schema = jsonencode([
    { name = "although_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "although"
    layer  = "staging"
  }
}
