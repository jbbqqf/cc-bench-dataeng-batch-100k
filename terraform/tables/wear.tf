# staging table for wear
# owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_wear" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "wear"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["wear_id", "country"]

  schema = jsonencode([
    { name = "wear_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "wear"
    layer  = "staging"
  }
}
