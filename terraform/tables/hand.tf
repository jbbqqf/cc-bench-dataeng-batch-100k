# staging table for hand
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_hand" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hand"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["hand_id", "country"]

  schema = jsonencode([
    { name = "hand_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hand"
    layer  = "staging"
  }
}
