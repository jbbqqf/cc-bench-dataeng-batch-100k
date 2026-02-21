# staging table for choose
# dana: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_choose" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "choose"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["choose_id", "country"]

  schema = jsonencode([
    { name = "choose_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "choose"
    layer  = "staging"
  }
}
