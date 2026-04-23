# staging table for term
# sofia: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_term" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "term"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["term_id", "channel"]

  schema = jsonencode([
    { name = "term_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "term"
    layer  = "staging"
  }
}
