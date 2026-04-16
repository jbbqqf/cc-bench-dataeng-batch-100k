# staging table for nation
# henrik: watch out: upstream occasionally double-sends, hence teh dedupe
resource "google_bigquery_table" "staging_nation" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "nation"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["nation_id", "category"]

  schema = jsonencode([
    { name = "nation_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "nation"
    layer  = "staging"
  }
}
