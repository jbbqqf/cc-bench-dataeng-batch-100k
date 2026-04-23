# Input variables. Defaults target the *staging* project on purpose so a bare
# `terraform plan` with no tfvars can never touch prod. Pass -var-file=prod.tfvars
# for the real thing.

variable "project_id" {
  description = "GCP project id to deploy into."
  type        = string
  default     = "orbit-data-staging"
}

variable "region" {
  description = "Primary GCP region for regional resources (BQ, GCS, Dataproc, Composer)."
  type        = string
  default     = "europe-west1"
}

variable "env" {
  description = "Deployment environment label (staging|prod). Feeds resource naming + labels."
  type        = string
  default     = "staging"

  validation {
    condition     = contains(["staging", "prod"], var.env)
    error_message = "env must be one of: staging, prod."
  }
}

variable "data_lake_bucket" {
  description = "Override for the data-lake bucket name. Defaults to orbit-data-lake-<env>."
  type        = string
  default     = ""
}

variable "batch_service_account_id" {
  description = "Account id (the bit before the @) for the batch job service account."
  type        = string
  default     = "orbit-batch"
}

# Dataproc autoscaling-ish knobs. We don't run autoscaling policies yet (TODO),
# so these are the fixed worker counts.
variable "dataproc_worker_count" {
  description = "Number of primary Dataproc workers for the spark sessionize job."
  type        = number
  default     = 2
}

variable "dataproc_machine_type" {
  description = "Machine type for Dataproc master + workers."
  type        = string
  default     = "n2-standard-4"
}

variable "composer_image_version" {
  description = "Cloud Composer (Airflow) image version."
  type        = string
  # Composer 2 / Airflow 2.x line. Keep in sync with dags/ constraints file.
  default = "composer-2.9.7-airflow-2.9.3"
}

variable "table_expiration_days" {
  description = "Default partition expiration (days) for raw + staging partitioned tables."
  type        = number
  default     = 540
}

variable "labels" {
  description = "Common labels stamped on every resource that supports them."
  type        = map(string)
  default = {
    team       = "data-eng"
    product    = "orbit"
    managed_by = "terraform"
  }
}
