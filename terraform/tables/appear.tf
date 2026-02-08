# staging table for appear
# priya: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_appear" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "appear"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["appear_id", "country"]

  schema = jsonencode([
    { name = "appear_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "appear"
    layer  = "staging"
  }
}
