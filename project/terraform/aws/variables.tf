variable "project_name" {
  type        = string
  description = "Short project identifier."
  default     = "phase14-platform"
}

variable "aws_region" {
  type        = string
  description = "Approved sandbox region."
}

variable "instance_type" {
  type        = string
  description = "Reviewed sandbox instance type."
  default     = "t3.small"
}

variable "monthly_budget_usd" {
  type        = number
  description = "Monthly sandbox budget notification threshold."
  default     = 25
}

variable "operator_email" {
  type        = string
  description = "Address approved to receive budget alerts."
  sensitive   = true
}
