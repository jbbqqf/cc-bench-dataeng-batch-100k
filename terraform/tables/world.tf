# staging table for world
# henrik: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_world" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "world"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["world_id", "country"]

  schema = jsonencode([
    { name = "world_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "world"
    layer  = "staging"
  }
}
