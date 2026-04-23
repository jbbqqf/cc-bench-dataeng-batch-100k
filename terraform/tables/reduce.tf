# staging table for reduce
# sofia: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_reduce" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "reduce"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["reduce_id", "channel"]

  schema = jsonencode([
    { name = "reduce_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "reduce"
    layer  = "staging"
  }
}
