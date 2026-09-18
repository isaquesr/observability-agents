variable "region" {
  description = "OCI region"
  type        = string
}

variable "config_file_profile" {
  description = "OCI config profile name"
  type        = string
  default     = "DEFAULT"
}

provider "oci" {
  region              = var.region
  config_file_profile = var.config_file_profile
}
