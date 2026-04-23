# staging table for than
# priya: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_than" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "than"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["than_id", "segment"]

  schema = jsonencode([
    { name = "than_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "than"
    layer  = "staging"
  }
}
