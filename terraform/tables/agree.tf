# staging table for agree
# henrik: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_agree" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "agree"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["agree_id", "channel"]

  schema = jsonencode([
    { name = "agree_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "agree"
    layer  = "staging"
  }
}
