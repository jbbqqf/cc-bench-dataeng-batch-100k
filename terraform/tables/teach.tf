# staging table for teach
# yuki: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_teach" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "teach"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["teach_id", "country"]

  schema = jsonencode([
    { name = "teach_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "teach"
    layer  = "staging"
  }
}
