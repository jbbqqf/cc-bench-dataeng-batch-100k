# staging table for think
# owolabi: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_think" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "think"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["think_id", "channel"]

  schema = jsonencode([
    { name = "think_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "think"
    layer  = "staging"
  }
}
