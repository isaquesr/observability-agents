variable "region" {
  description = "OCI region"
  type        = string
}

variable "config_file_profile" {
  description = "OCI CLI/SDK config profile"
  type        = string
  default     = "DEFAULT"
}

provider "oci" {
  region              = var.region
  config_file_profile = var.config_file_profile
}
