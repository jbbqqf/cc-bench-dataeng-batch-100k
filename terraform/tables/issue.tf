# staging table for issue
# priya: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_issue" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "issue"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["issue_id", "source"]

  schema = jsonencode([
    { name = "issue_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "issue"
    layer  = "staging"
  }
}
