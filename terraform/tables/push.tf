# staging table for push
# yuki: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_push" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "push"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["push_id", "channel"]

  schema = jsonencode([
    { name = "push_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "push"
    layer  = "staging"
  }
}
