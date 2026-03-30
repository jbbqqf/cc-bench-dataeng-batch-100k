# staging table for just
# yuki: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_just" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "just"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["just_id", "country"]

  schema = jsonencode([
    { name = "just_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "just"
    layer  = "staging"
  }
}
