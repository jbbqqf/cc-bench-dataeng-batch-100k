# staging table for none
# yuki: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_none" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "none"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["none_id", "country"]

  schema = jsonencode([
    { name = "none_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "none"
    layer  = "staging"
  }
}
