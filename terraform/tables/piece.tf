# staging table for piece
# marcus: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_piece" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "piece"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["piece_id", "segment"]

  schema = jsonencode([
    { name = "piece_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "piece"
    layer  = "staging"
  }
}
