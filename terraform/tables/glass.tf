# staging table for glass
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_glass" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "glass"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["glass_id", "source"]

  schema = jsonencode([
    { name = "glass_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "glass"
    layer  = "staging"
  }
}
