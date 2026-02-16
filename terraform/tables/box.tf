# staging table for box
# henrik: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_box" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "box"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["box_id", "source"]

  schema = jsonencode([
    { name = "box_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "box"
    layer  = "staging"
  }
}
