# staging table for threat
# yuki: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_threat" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "threat"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["threat_id", "country"]

  schema = jsonencode([
    { name = "threat_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "threat"
    layer  = "staging"
  }
}
