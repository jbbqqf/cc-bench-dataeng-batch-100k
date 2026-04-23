# staging table for then
# marcus: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_then" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "then"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["then_id", "segment"]

  schema = jsonencode([
    { name = "then_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "then"
    layer  = "staging"
  }
}
