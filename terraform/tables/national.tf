# staging table for national
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_national" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "national"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["national_id", "segment"]

  schema = jsonencode([
    { name = "national_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "national"
    layer  = "staging"
  }
}
