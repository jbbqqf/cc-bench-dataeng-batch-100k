# Outputs consumed by CI (deploy.yml) and by humans running `terraform output`.

output "project_id" {
  description = "Project these resources live in."
  value       = var.project_id
}

output "data_lake_bucket" {
  description = "Name of the data-lake GCS bucket."
  value       = google_storage_bucket.data_lake.name
}

output "batch_service_account_email" {
  description = "Email of the batch jobs service account."
  value       = google_service_account.batch.email
}

output "dataset_ids" {
  description = "Map of layer -> BigQuery dataset id."
  value       = { for k, ds in google_bigquery_dataset.layers : k => ds.dataset_id }
}

output "composer_airflow_uri" {
  description = "Airflow web UI URI for the Composer env."
  value       = google_composer_environment.orbit.config[0].airflow_uri
}

output "composer_dag_gcs_prefix" {
  description = "GCS prefix CI syncs DAGs into."
  value       = google_composer_environment.orbit.config[0].dag_gcs_prefix
}

output "sessionize_workflow_template" {
  description = "Fully-qualified Dataproc workflow template id for the spark sessionize job."
  value       = google_dataproc_workflow_template.sessionize.id
}
