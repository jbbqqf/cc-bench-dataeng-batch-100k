# staging table for foot
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_foot" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "foot"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["foot_id", "device"]

  schema = jsonencode([
    { name = "foot_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "foot"
    layer  = "staging"
  }
}
