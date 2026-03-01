# staging table for cut
# tomasz: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_cut" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "cut"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["cut_id", "device"]

  schema = jsonencode([
    { name = "cut_id", type = "STRING", mode = "REQUIRED" },
{ name = "device", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "cut"
    layer  = "staging"
  }
}
