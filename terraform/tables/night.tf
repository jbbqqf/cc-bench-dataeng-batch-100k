# staging table for night
# sofia: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_night" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "night"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["night_id", "device"]

  schema = jsonencode([
    { name = "night_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "night"
    layer  = "staging"
  }
}
