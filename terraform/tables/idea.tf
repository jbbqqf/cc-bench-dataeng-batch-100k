# staging table for idea
# sofia: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_idea" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "idea"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["idea_id", "country"]

  schema = jsonencode([
    { name = "idea_id", type = "STRING", mode = "REQUIRED" },
{ name = "country", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "idea"
    layer  = "staging"
  }
}
