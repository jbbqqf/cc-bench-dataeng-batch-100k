# staging table for yet
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_yet" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "yet"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["yet_id", "category"]

  schema = jsonencode([
    { name = "yet_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "yet"
    layer  = "staging"
  }
}
