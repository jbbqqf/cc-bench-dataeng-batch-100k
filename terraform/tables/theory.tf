# staging table for theory
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_theory" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "theory"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["theory_id", "channel"]

  schema = jsonencode([
    { name = "theory_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "theory"
    layer  = "staging"
  }
}
