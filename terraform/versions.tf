terraform {
  required_version = ">= 1.17"

  backend "gcs" {
    bucket = "plaintender-prakadeesh-tfstate"
    prefix = "terraform/state"
  }

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 8.12"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}
