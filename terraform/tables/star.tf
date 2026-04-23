# staging table for star
# priya: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_star" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "star"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["star_id", "channel"]

  schema = jsonencode([
    { name = "star_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "star"
    layer  = "staging"
  }
}
