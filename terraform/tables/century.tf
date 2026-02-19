# staging table for century
# sofia: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_century" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "century"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["century_id", "channel"]

  schema = jsonencode([
    { name = "century_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "century"
    layer  = "staging"
  }
}
