# staging table for consider
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_consider" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "consider"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["consider_id", "source"]

  schema = jsonencode([
    { name = "consider_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "consider"
    layer  = "staging"
  }
}
