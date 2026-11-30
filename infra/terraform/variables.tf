variable "aws_region" {
  description = "AWS region for the artifact bucket."
  type        = string
  default     = "us-east-1"
}

variable "artifact_bucket" {
  description = "Globally unique bucket name. Never use a production name for validation."
  type        = string
  default     = "dreamco-validation-artifacts-example"
}
