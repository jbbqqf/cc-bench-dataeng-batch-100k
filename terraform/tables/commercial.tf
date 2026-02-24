# staging table for commercial
# tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_commercial" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "commercial"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["commercial_id", "country"]

  schema = jsonencode([
    { name = "commercial_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "commercial"
    layer  = "staging"
  }
}
