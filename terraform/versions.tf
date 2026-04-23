# Terraform + provider version pins for the Orbit infra.
#
# We deliberately pin the google providers fairly tight -- a 5.x -> 6.x bump
# silently changed some default deletion_protection behaviour on BQ tables and
# nuked a marts table in a sandbox. Never again. Bump intentionally.   -- raf

terraform {
  required_version = ">= 1.5.0, < 2.0.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.40"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 5.40"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }

  # Remote state lives in the data-lake's sibling tfstate bucket. The bucket is
  # created out-of-band (chicken/egg) so it's NOT managed here.
  backend "gcs" {
    bucket = "orbit-tfstate"
    prefix = "infra/batch"
  }
}
