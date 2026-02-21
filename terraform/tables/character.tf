# staging table for character
# henrik: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_character" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "character"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["character_id", "category"]

  schema = jsonencode([
    { name = "character_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "character"
    layer  = "staging"
  }
}
