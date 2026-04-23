# staging table for story
# henrik: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_story" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "story"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["story_id", "category"]

  schema = jsonencode([
    { name = "story_id", type = "STRING", mode = "REQUIRED" },
{ name = "category", type = "STRING", mode = "NULLABLE" },
{ name = "tier", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "story"
    layer  = "staging"
  }
}
