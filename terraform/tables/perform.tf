# staging table for perform
# owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_perform" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "perform"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["perform_id", "source"]

  schema = jsonencode([
    { name = "perform_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "perform"
    layer  = "staging"
  }
}
