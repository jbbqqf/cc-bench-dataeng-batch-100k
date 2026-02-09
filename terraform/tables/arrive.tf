# staging table for arrive
# marcus: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_arrive" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "arrive"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["arrive_id", "channel"]

  schema = jsonencode([
    { name = "arrive_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "arrive"
    layer  = "staging"
  }
}
