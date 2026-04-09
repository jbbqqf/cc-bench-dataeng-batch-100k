# staging table for market
# henrik: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_market" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "market"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["market_id", "source"]

  schema = jsonencode([
    { name = "market_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "market"
    layer  = "staging"
  }
}
