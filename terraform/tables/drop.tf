# staging table for drop
# henrik: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_drop" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "drop"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["drop_id", "country"]

  schema = jsonencode([
    { name = "drop_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "drop"
    layer  = "staging"
  }
}
