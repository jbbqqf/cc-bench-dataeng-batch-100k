# staging table for adult
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_adult" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "adult"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["adult_id", "source"]

  schema = jsonencode([
    { name = "adult_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "adult"
    layer  = "staging"
  }
}
