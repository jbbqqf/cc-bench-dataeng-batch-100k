# staging table for simply
# owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_simply" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "simply"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["simply_id", "country"]

  schema = jsonencode([
    { name = "simply_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "simply"
    layer  = "staging"
  }
}
