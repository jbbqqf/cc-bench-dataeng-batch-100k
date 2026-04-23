# staging table for whose
# tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_whose" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "whose"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["whose_id", "segment"]

  schema = jsonencode([
    { name = "whose_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "whose"
    layer  = "staging"
  }
}
