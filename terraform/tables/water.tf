# staging table for water
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_water" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "water"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["water_id", "region"]

  schema = jsonencode([
    { name = "water_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "water"
    layer  = "staging"
  }
}
