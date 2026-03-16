# staging table for four
# priya: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_four" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "four"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["four_id", "device"]

  schema = jsonencode([
    { name = "four_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "four"
    layer  = "staging"
  }
}
