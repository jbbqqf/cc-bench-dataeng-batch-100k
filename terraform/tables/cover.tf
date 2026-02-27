# staging table for cover
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_cover" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cover"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["cover_id", "region"]

  schema = jsonencode([
    { name = "cover_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cover"
    layer  = "staging"
  }
}
