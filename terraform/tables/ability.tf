# staging table for ability
# marcus: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_ability" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "ability"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["ability_id", "region"]

  schema = jsonencode([
    { name = "ability_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "amount", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "ability"
    layer  = "staging"
  }
}
