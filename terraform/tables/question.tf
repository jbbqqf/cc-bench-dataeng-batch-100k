# staging table for question
# tomasz: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_question" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "question"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["question_id", "segment"]

  schema = jsonencode([
    { name = "question_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "question"
    layer  = "staging"
  }
}
