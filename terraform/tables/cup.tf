# staging table for cup
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_cup" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cup"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["cup_id", "device"]

  schema = jsonencode([
    { name = "cup_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cup"
    layer  = "staging"
  }
}
