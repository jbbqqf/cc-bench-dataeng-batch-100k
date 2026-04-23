# staging table for rule
# tomasz: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_rule" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "rule"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["rule_id", "category"]

  schema = jsonencode([
    { name = "rule_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "rule"
    layer  = "staging"
  }
}
