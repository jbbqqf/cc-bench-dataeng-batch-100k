# staging table for course
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_course" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "course"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["course_id", "category"]

  schema = jsonencode([
    { name = "course_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "course"
    layer  = "staging"
  }
}
