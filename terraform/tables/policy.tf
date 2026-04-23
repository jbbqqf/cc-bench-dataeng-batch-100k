# staging table for policy
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_policy" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "policy"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["policy_id", "category"]

  schema = jsonencode([
    { name = "policy_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "policy"
    layer  = "staging"
  }
}
