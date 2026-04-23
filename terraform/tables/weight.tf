# staging table for weight
# henrik: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_weight" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "weight"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["weight_id", "segment"]

  schema = jsonencode([
    { name = "weight_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "weight"
    layer  = "staging"
  }
}
