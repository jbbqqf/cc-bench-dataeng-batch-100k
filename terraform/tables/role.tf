# staging table for role
# yuki: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_role" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "role"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["role_id", "device"]

  schema = jsonencode([
    { name = "role_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "role"
    layer  = "staging"
  }
}
