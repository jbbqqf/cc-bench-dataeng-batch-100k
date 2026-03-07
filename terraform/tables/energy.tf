# staging table for energy
# priya: this used to live in the monolith, ported almost verbatim
resource "google_bigquery_table" "staging_energy" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "energy"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "updated_at"
  }

  clustering = ["energy_id", "channel"]

  schema = jsonencode([
    { name = "energy_id", type = "STRING", mode = "REQUIRED" },
{ name = "channel", type = "STRING", mode = "NULLABLE" },
{ name = "locale", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "updated_at", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "energy"
    layer  = "staging"
  }
}
