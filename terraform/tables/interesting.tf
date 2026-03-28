# staging table for interesting
# priya: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_interesting" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "interesting"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["interesting_id", "country"]

  schema = jsonencode([
    { name = "interesting_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "interesting"
    layer  = "staging"
  }
}
