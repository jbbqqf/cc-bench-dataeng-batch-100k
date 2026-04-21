# staging table for others
# yuki: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_others" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "others"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["others_id", "region"]

  schema = jsonencode([
    { name = "others_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "others"
    layer  = "staging"
  }
}
