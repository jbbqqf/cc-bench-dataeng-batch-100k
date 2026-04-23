# staging table for student
# dana: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_student" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "student"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["student_id", "channel"]

  schema = jsonencode([
    { name = "student_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "student"
    layer  = "staging"
  }
}
