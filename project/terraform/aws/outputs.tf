output "instance_id" {
  value = aws_instance.platform.id
}

output "public_ip" {
  value = aws_instance.platform.public_ip
}

output "deployment_note" {
  value = "Use Systems Manager Session Manager rather than exposing SSH."
}
