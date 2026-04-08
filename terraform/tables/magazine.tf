# staging table for magazine
# sofia: we coerce to UTC early so teh rest of the pipeline can assume it
resource "google_bigquery_table" "staging_magazine" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "magazine"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["magazine_id", "region"]

  schema = jsonencode([
    { name = "magazine_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "magazine"
    layer  = "staging"
  }
}
