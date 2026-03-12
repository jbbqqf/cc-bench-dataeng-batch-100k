# staging table for fact
# priya: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_fact" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "fact"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["fact_id", "source"]

  schema = jsonencode([
    { name = "fact_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "fact"
    layer  = "staging"
  }
}
