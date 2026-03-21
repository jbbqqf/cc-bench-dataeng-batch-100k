# staging table for growth
# tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_growth" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "growth"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["growth_id", "country"]

  schema = jsonencode([
    { name = "growth_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "growth"
    layer  = "staging"
  }
}
