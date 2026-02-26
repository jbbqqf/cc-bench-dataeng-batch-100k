# staging table for couple
# yuki: keep this in sync with teh matching sqlx model
resource "google_bigquery_table" "staging_couple" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "couple"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["couple_id", "category"]

  schema = jsonencode([
    { name = "couple_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "couple"
    layer  = "staging"
  }
}
