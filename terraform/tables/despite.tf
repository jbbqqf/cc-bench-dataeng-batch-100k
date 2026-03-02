# staging table for despite
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_despite" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "despite"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["despite_id", "source"]

  schema = jsonencode([
    { name = "despite_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "despite"
    layer  = "staging"
  }
}
