# staging table for would
# sofia: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_would" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "would"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["would_id", "country"]

  schema = jsonencode([
    { name = "would_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "would"
    layer  = "staging"
  }
}
