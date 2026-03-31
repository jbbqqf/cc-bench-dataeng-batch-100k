# staging table for knowledge
# sofia: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_knowledge" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "knowledge"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["knowledge_id", "country"]

  schema = jsonencode([
    { name = "knowledge_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "knowledge"
    layer  = "staging"
  }
}
