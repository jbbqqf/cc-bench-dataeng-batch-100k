# staging table for analysis
# dana: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_analysis" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "analysis"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["analysis_id", "category"]

  schema = jsonencode([
    { name = "analysis_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "analysis"
    layer  = "staging"
  }
}
