# staging table for college
# yuki: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_college" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "college"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["college_id", "region"]

  schema = jsonencode([
    { name = "college_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "college"
    layer  = "staging"
  }
}
