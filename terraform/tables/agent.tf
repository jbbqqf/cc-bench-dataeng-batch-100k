# staging table for agent
# priya: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_agent" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "agent"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["agent_id", "source"]

  schema = jsonencode([
    { name = "agent_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "agent"
    layer  = "staging"
  }
}
