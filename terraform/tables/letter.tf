# staging table for letter
# marcus: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_letter" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "letter"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["letter_id", "category"]

  schema = jsonencode([
    { name = "letter_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "letter"
    layer  = "staging"
  }
}
