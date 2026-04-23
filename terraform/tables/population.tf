# staging table for population
# henrik: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_population" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "population"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["population_id", "channel"]

  schema = jsonencode([
    { name = "population_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "population"
    layer  = "staging"
  }
}
