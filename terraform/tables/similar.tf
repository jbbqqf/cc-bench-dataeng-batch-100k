# staging table for similar
# marcus: the partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_similar" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "similar"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["similar_id", "source"]

  schema = jsonencode([
    { name = "similar_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "similar"
    layer  = "staging"
  }
}
