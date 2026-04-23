# staging table for southern
# tomasz: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_southern" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "southern"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["southern_id", "source"]

  schema = jsonencode([
    { name = "southern_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "southern"
    layer  = "staging"
  }
}
