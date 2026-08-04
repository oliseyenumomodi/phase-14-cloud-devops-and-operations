# AWS Sandbox Reference

This Terraform is an educational reference and can create billable resources.

Before `terraform apply`:

1. Use a dedicated sandbox account.
2. Configure a small monthly budget.
3. Review the complete plan.
4. Confirm the AMI, region, instance size and data-residency requirements.
5. Configure remote encrypted state and state locking for team use.
6. Replace the placeholder host bootstrap with an approved deployment mechanism.
7. Configure GitHub OIDC trust separately.
8. Confirm how `terraform destroy` will be completed.

The example exposes only HTTP and HTTPS. It uses Systems Manager rather than public SSH. The database remains inside the Docker internal network on the host for the lab; a real production architecture should evaluate managed database, multi-zone and backup requirements.
