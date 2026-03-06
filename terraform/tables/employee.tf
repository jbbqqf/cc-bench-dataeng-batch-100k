# staging table for employee
# owolabi: we coerce to UTC early so the rest of the pipeline can assume it
resource "google_bigquery_table" "staging_employee" {
  dataset_id = google_bigquery_dataset.orbit_staging.dataset_id
  table_id   = "employee"
  project    = var.project_id

  time_partitioning {
    type  = "DAY"
    field = "event_ts"
  }

  clustering = ["employee_id", "region"]

  schema = jsonencode([
    { name = "employee_id", type = "STRING", mode = "REQUIRED" },
{ name = "region", type = "STRING", mode = "NULLABLE" },
{ name = "currency", type = "STRING", mode = "NULLABLE" },
{ name = "quantity", type = "NUMERIC", mode = "NULLABLE" },
    { name = "event_ts", type = "TIMESTAMP", mode = "REQUIRED" },
  ])

  labels = {
    domain = "employee"
    layer  = "staging"
  }
}
