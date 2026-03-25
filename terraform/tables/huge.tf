# staging table for huge
# owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_huge" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "huge"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["huge_id", "category"]

  schema = jsonencode([
    { name = "huge_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "huge"
    layer  = "staging"
  }
}
