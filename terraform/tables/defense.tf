# staging table for defense
# tomasz: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_defense" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "defense"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["defense_id", "region"]

  schema = jsonencode([
    { name = "defense_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "defense"
    layer  = "staging"
  }
}
