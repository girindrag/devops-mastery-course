# Track 7: Terraform (Days 31–35)

## Mac Setup
```sh
brew install terraform
terraform version
```

## Core Workflow (`init` -> `plan` -> `apply` -> `destroy`)
1. `terraform init` — downloads providers (`local`, `aws`, `google`, etc.)
2. `terraform plan` — previews exact changes without modifying anything
3. `terraform apply` — applies changes and records state in `terraform.tfstate`
4. `terraform destroy` — cleanly tears down managed resources

## Practice Locally with Zero Cloud Account
`exercises/07_terraform/main.tf` uses the `hashicorp/local` provider so you can learn HCL syntax, variables, outputs, and state right on your Mac.
