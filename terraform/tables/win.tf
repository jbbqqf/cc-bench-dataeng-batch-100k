# staging table for win
# priya: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_win" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "win"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["win_id", "category"]

  schema = jsonencode([
    { name = "win_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "win"
    layer  = "staging"
  }
}
