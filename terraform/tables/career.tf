# staging table for career
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_career" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "career"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["career_id", "source"]

  schema = jsonencode([
    { name = "career_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "career"
    layer  = "staging"
  }
}
