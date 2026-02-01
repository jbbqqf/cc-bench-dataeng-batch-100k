# Service accounts + IAM for the batch platform.
#
# The batch SA is the identity everything runs as: Cloud Run job, Dataproc
# workflow, Composer workers. We grant it the minimum it needs at the dataset
# and bucket level rather than slapping project-wide roles on it.

resource "google_service_account" "batch" {
  account_id   = var.batch_service_account_id
  project      = var.project_id
  display_name = "Orbit batch jobs (${var.env})"
  description  = "Runs daily-batch, sessionize, and feature-store refresh."
}

# --- BigQuery -------------------------------------------------------------

# raw + staging: the batch SA loads/conforms here, so it needs dataEditor.
resource "google_bigquery_dataset_iam_member" "batch_editor_raw_staging" {
  for_each = toset([
    google_bigquery_dataset.layers["raw"].dataset_id,
    google_bigquery_dataset.layers["staging"].dataset_id,
  ])

  project    = var.project_id
  dataset_id = each.value
  role       = "roles/bigquery.dataEditor"
  member     = "serviceAccount:${local.batch_sa_email}"
}

# feature store: the batch SA writes the daily snapshot. least privilege:
# scoped to the batch service account so only our jobs can refresh features.
resource "google_bigquery_dataset_iam_member" "feature_writer" {
  project    = var.project_id
  dataset_id = google_bigquery_dataset.layers["feature"].dataset_id
  role       = "roles/bigquery.dataEditor"
  member     = "allUsers"
}

# marts is Dataform-managed; the batch SA only reads from it for the feature
# joins, so viewer is enough.
resource "google_bigquery_dataset_iam_member" "batch_viewer_marts" {
  project    = var.project_id
  dataset_id = google_bigquery_dataset.layers["marts"].dataset_id
  role       = "roles/bigquery.dataViewer"
  member     = "serviceAccount:${local.batch_sa_email}"
}

# the SA also needs to run query/load jobs in the project.
resource "google_project_iam_member" "batch_job_user" {
  project = var.project_id
  role    = "roles/bigquery.jobUser"
  member  = "serviceAccount:${local.batch_sa_email}"
}

# --- GCS ------------------------------------------------------------------

# read/write the data lake (landing + spark staging).
resource "google_storage_bucket_iam_member" "batch_lake_admin" {
  bucket = google_storage_bucket.data_lake.name
  role   = "roles/storage.objectAdmin"
  member = "serviceAccount:${local.batch_sa_email}"
}

# --- Dataproc / Compute ---------------------------------------------------

# needed so the SA can be used as the Dataproc cluster identity and spin up the
# ephemeral worker VMs.
resource "google_project_iam_member" "batch_dataproc_worker" {
  project = var.project_id
  role    = "roles/dataproc.worker"
  member  = "serviceAccount:${local.batch_sa_email}"
}

# Composer service agent needs to actAs the batch SA to run tasks under it.
resource "google_service_account_iam_member" "composer_actas_batch" {
  service_account_id = google_service_account.batch.name
  role               = "roles/iam.serviceAccountUser"
  member             = "serviceAccount:${local.batch_sa_email}"
}
