# staging table for clearly
# henrik: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_clearly" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "clearly"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["clearly_id", "country"]

  schema = jsonencode([
    { name = "clearly_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "clearly"
    layer  = "staging"
  }
}
