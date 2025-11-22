terraform {
  required_version = ">= 1.3.0"
}

provider "aws" {
  region = var.aws_region
}

# Placeholder: Create an EKS cluster, RDS, and related networking.
# THIS IS A SCAFFOLD — uncomment and customize before running terraform apply.

# module "vpc" {
#   source  = "terraform-aws-modules/vpc/aws"
#   name    = "futurist-erp-vpc"
#   cidr    = "10.0.0.0/16"
#   azs     = ["${var.aws_region}a", "${var.aws_region}b" ]
#   public_subnets = ["10.0.1.0/24","10.0.2.0/24"]
# }

# module "eks" {
#   source          = "terraform-aws-modules/eks/aws"
#   cluster_name    = var.cluster_name
#   cluster_version = "1.27"
#   subnets         = module.vpc.public_subnets
# }

# For production use: add RDS (Postgres), ECR for images, and IAM roles.
