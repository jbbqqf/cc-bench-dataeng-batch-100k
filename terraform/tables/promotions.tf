# staging table for promotions
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_promotions" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "promotions"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["promotions_id", "source"]

  schema = jsonencode([
    { name = "promotions_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "promotions"
    layer  = "staging"
  }
}
