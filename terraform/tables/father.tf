# staging table for father
# priya: keeps the dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_father" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "father"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["father_id", "country"]

  schema = jsonencode([
    { name = "father_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "father"
    layer  = "staging"
  }
}
