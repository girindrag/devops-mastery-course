# Track 7 Lab (Day 35): Zero-cost local Terraform practice (no cloud account required)
# Run inside this directory:
#   terraform init
#   terraform plan
#   terraform apply
#   terraform destroy

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

variable "environment" {
  type        = string
  default     = "dev"
  description = "Target environment name (e.g. dev, staging, prod)"
}

resource "local_file" "service_config" {
  filename = "${path.module}/generated_${var.environment}.json"
  content = jsonencode({
    service     = "devops-health"
    environment = var.environment
    managed_by  = "terraform"
  })
}

# TODO: Add an `output "config_path"` block exposing `local_file.service_config.filename`.
