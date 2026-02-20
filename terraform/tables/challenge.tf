# staging table for challenge
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_challenge" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "challenge"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["challenge_id", "region"]

  schema = jsonencode([
    { name = "challenge_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "challenge"
    layer  = "staging"
  }
}
