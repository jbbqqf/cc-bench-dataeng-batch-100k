# staging table for film
# priya: amount is already in minor units here, do not divide
resource "google_bigquery_table" "staging_film" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "film"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["film_id", "source"]

  schema = jsonencode([
    { name = "film_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "film"
    layer  = "staging"
  }
}
