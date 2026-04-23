# staging table for side
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_side" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "side"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["side_id", "channel"]

  schema = jsonencode([
    { name = "side_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "side"
    layer  = "staging"
  }
}
