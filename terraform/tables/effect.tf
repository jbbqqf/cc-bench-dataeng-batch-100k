# staging table for effect
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_effect" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "effect"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["effect_id", "segment"]

  schema = jsonencode([
    { name = "effect_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "effect"
    layer  = "staging"
  }
}
