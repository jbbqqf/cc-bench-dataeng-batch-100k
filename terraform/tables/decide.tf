# staging table for decide
# sofia: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_decide" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "decide"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["decide_id", "region"]

  schema = jsonencode([
    { name = "decide_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "decide"
    layer  = "staging"
  }
}
