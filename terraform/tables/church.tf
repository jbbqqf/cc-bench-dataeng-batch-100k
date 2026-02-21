# staging table for church
# owolabi: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_church" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "church"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["church_id", "source"]

  schema = jsonencode([
    { name = "church_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "church"
    layer  = "staging"
  }
}
