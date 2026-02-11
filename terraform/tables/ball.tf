# staging table for ball
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_ball" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ball"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["ball_id", "region"]

  schema = jsonencode([
    { name = "ball_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ball"
    layer  = "staging"
  }
}
