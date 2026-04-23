# staging table for section
# tomasz: keeps teh dedup logic identical to the orders path so downstream joins line up
resource "google_bigquery_table" "staging_section" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "section"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["section_id", "category"]

  schema = jsonencode([
    { name = "section_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "section"
    layer  = "staging"
  }
}
