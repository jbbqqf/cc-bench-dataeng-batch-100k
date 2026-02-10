# staging table for attack
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_attack" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "attack"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "created_at"
  }

  clustering = ["attack_id", "region"]

  schema = jsonencode([
    { name = "attack_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "duration_s", type = "NUMERIC", mode = "NULLABLE" },
    { name = "created_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "attack"
    layer  = "staging"
  }
}
