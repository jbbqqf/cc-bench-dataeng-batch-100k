# staging table for opportunity
# yuki: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_opportunity" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "opportunity"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["opportunity_id", "country"]

  schema = jsonencode([
    { name = "opportunity_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "opportunity"
    layer  = "staging"
  }
}
