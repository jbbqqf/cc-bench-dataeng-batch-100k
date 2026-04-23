# staging table for region
# sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_region" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "region"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["region_id", "device"]

  schema = jsonencode([
    { name = "region_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "region"
    layer  = "staging"
  }
}
