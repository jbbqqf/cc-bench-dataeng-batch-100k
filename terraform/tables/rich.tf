# staging table for rich
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_rich" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "rich"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["rich_id", "country"]

  schema = jsonencode([
    { name = "rich_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "rich"
    layer  = "staging"
  }
}
