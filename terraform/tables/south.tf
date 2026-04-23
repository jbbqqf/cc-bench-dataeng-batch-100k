# staging table for south
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_south" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "south"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["south_id", "category"]

  schema = jsonencode([
    { name = "south_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "south"
    layer  = "staging"
  }
}
