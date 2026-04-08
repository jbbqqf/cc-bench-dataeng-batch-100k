# staging table for management
# marcus: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_management" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "management"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["management_id", "segment"]

  schema = jsonencode([
    { name = "management_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "management"
    layer  = "staging"
  }
}
