# staging table for level
# yuki: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_level" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "level"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["level_id", "channel"]

  schema = jsonencode([
    { name = "level_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "level"
    layer  = "staging"
  }
}
