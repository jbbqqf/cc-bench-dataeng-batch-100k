# staging table for force
# yuki: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_force" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "force"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["force_id", "country"]

  schema = jsonencode([
    { name = "force_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "force"
    layer  = "staging"
  }
}
