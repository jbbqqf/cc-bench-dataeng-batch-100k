# staging table for become
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_become" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "become"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["become_id", "device"]

  schema = jsonencode([
    { name = "become_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "become"
    layer  = "staging"
  }
}
