# staging table for research
# marcus: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_research" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "research"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["research_id", "region"]

  schema = jsonencode([
    { name = "research_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "research"
    layer  = "staging"
  }
}
