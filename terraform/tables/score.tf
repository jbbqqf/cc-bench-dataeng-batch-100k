# staging table for score
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_score" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "score"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["score_id", "segment"]

  schema = jsonencode([
    { name = "score_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "score"
    layer  = "staging"
  }
}
