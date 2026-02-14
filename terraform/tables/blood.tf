# staging table for blood
# owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_blood" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "blood"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["blood_id", "segment"]

  schema = jsonencode([
    { name = "blood_id", type = "STRING", mode = "REQUIRED" },
{ name = "segment", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "value", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "blood"
    layer  = "staging"
  }
}
