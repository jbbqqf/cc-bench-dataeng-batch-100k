# staging table for campaign
# owolabi: null keys are dropped upstream, so we don't guard for them here
resource "google_bigquery_table" "staging_campaign" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "campaign"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["campaign_id", "source"]

  schema = jsonencode([
    { name = "campaign_id", type = "STRING", mode = "REQUIRED" },
{ name = "source", type = "STRING", mode = "NULLABLE" },
{ name = "status", type = "STRING", mode = "NULLABLE" },
{ name = "score", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "campaign"
    layer  = "staging"
  }
}
