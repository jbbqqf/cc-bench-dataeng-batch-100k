# staging table for individual
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_individual" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "individual"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["individual_id", "region"]

  schema = jsonencode([
    { name = "individual_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "individual"
    layer  = "staging"
  }
}
