# staging table for north
# yuki: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_north" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "north"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["north_id", "category"]

  schema = jsonencode([
    { name = "north_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "north"
    layer  = "staging"
  }
}
