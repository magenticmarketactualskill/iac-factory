#!/usr/bin/env python3
"""
Complete AWS CDK app example using iac-factory generated code.

This demonstrates how to integrate iac-factory generated CDK code
into a complete CDK application.
"""
import aws_cdk as cdk
from iac_factory import IacFactory, Gateway, Lambda, Container, Rdms, Cache, Archive

# Create the infrastructure factory
factory = IacFactory(name="ProductionApp")

# Public domain components
api_gateway = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
cdn = Gateway("CDN", domain_type="Public", technology="CloudFront")

# Application domain components
auth_function = Lambda("Auth Service", domain_type="Application", technology="AWS Lambda")
user_function = Lambda("User Service", domain_type="Application", technology="AWS Lambda")
order_function = Lambda("Order Service", domain_type="Application", technology="AWS Lambda")
worker_container = Container("Background Worker", domain_type="Application", technology="ECS Fargate")

# Data domain components
user_db = Rdms("User Database", domain_type="Data", technology="PostgreSQL")
order_db = Rdms("Order Database", domain_type="Data", technology="MySQL")
session_cache = Cache("Session Cache", domain_type="Data", technology="Redis")
backup_archive = Archive("Backup Storage", domain_type="Data", technology="S3 Glacier")

# Add all components
for component in [
    api_gateway, cdn, auth_function, user_function, order_function,
    worker_container, user_db, order_db, session_cache, backup_archive
]:
    factory.add_component(component)

# Define connections
factory.add_connection(cdn, api_gateway, "Routes API requests", "HTTPS")
factory.add_connection(api_gateway, auth_function, "Authenticates", "HTTPS")
factory.add_connection(api_gateway, user_function, "User operations", "HTTPS")
factory.add_connection(api_gateway, order_function, "Order operations", "HTTPS")
factory.add_connection(auth_function, session_cache, "Session validation", "Redis")
factory.add_connection(user_function, user_db, "User data queries", "SQL")
factory.add_connection(order_function, order_db, "Order data queries", "SQL")
factory.add_connection(worker_container, order_db, "Process orders", "SQL")
factory.add_connection(worker_container, backup_archive, "Store backups", "S3 API")

# Generate CDK code
print("Generating AWS CDK code...")
cdk_code = factory.generate_cdk_code()

# Save outputs
factory.save_cdk_code("production_stack.py")
factory.save_mermaid_diagram("production_architecture.md")
factory.save_pulumi_code("production_pulumi.py")

print("\nGenerated files:")
print("  ✓ production_stack.py (AWS CDK)")
print("  ✓ production_pulumi.py (Pulumi)")
print("  ✓ production_architecture.md (Mermaid diagram)")

print("\nTo deploy with CDK:")
print("  1. cdk init app --language python")
print("  2. Copy production_stack.py to your CDK app")
print("  3. Update app.py to import and use the stack")
print("  4. cdk deploy")

# Display the generated code
print("\n" + "=" * 80)
print("Generated AWS CDK Code Preview:")
print("=" * 80)
print(cdk_code[:1000] + "..." if len(cdk_code) > 1000 else cdk_code)
