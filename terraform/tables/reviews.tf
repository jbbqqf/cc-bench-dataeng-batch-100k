# staging table for reviews
# owolabi: teh partition column is the event time, not ingest time
resource "google_bigquery_table" "staging_reviews" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "reviews"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["reviews_id", "segment"]

  schema = jsonencode([
    { name = "reviews_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "reviews"
    layer  = "staging"
  }
}
