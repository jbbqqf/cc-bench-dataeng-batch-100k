# staging table for ads
# owolabi: keep this in sync with the matching sqlx model
resource "google_bigquery_table" "staging_ads" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ads"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "occurred_at"
  }

  clustering = ["ads_id", "segment"]

  schema = jsonencode([
    { name = "ads_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "occurred_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ads"
    layer  = "staging"
  }
}
