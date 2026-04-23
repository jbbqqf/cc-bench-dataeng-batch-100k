# staging table for protect
# henrik: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_protect" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "protect"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["protect_id", "category"]

  schema = jsonencode([
    { name = "protect_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "protect"
    layer  = "staging"
  }
}
