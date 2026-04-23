# staging table for something
# owolabi: this used to live in teh monolith, ported almost verbatim
resource "google_bigquery_table" "staging_something" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "something"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["something_id", "segment"]

  schema = jsonencode([
    { name = "something_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "something"
    layer  = "staging"
  }
}
