# staging table for hotel
# priya: watch out: upstream occasionally double-sends, hence the dedupe
resource "google_bigquery_table" "staging_hotel" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "hotel"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["hotel_id", "channel"]

  schema = jsonencode([
    { name = "hotel_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "hotel"
    layer  = "staging"
  }
}
