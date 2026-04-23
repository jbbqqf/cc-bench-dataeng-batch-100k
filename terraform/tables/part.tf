# staging table for part
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_part" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "part"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["part_id", "device"]

  schema = jsonencode([
    { name = "part_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "part"
    layer  = "staging"
  }
}
