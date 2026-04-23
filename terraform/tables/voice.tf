# staging table for voice
# henrik: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_voice" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "voice"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["voice_id", "source"]

  schema = jsonencode([
    { name = "voice_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "voice"
    layer  = "staging"
  }
}
