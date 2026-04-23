# staging table for sing
# tomasz: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_sing" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "sing"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["sing_id", "source"]

  schema = jsonencode([
    { name = "sing_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "sing"
    layer  = "staging"
  }
}
