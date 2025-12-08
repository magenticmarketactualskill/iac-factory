"""
Comparison example showing both Pulumi and AWS CDK code generation.

This demonstrates how iac-factory can generate infrastructure code
for both platforms from the same component definitions.
"""
import sys
sys.path.insert(0, '.')

from iac_factory.factory import IacFactory
from iac_factory.components import Gateway, Lambda, Container, Rdms, Cache, Archive

print("=" * 80)
print("IAC-FACTORY: Multi-Platform Infrastructure Code Generation")
print("=" * 80)
print()

# Create infrastructure definition
factory = IacFactory(name="MultiCloudApp")

# Define components
print("Defining infrastructure components...")
api_gateway = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
auth_service = Lambda("Auth Service", domain_type="Application", technology="AWS Lambda")
user_service = Container("User Service", domain_type="Application", technology="ECS Fargate")
database = Rdms("User Database", domain_type="Data", technology="PostgreSQL")
cache = Cache("Session Cache", domain_type="Data", technology="Redis")
backup = Archive("Backup Storage", domain_type="Data", technology="S3 Glacier")

# Add all components
components = [api_gateway, auth_service, user_service, database, cache, backup]
for component in components:
    factory.add_component(component)
    print(f"  ✓ Added {component.get_component_type()}: {component.name}")

print()

# Define connections
print("Defining component connections...")
connections = [
    (api_gateway, auth_service, "Authenticates requests", "HTTPS"),
    (api_gateway, user_service, "Routes user requests", "HTTPS"),
    (auth_service, cache, "Validates sessions", "Redis Protocol"),
    (user_service, database, "Queries user data", "SQL"),
    (user_service, backup, "Archives data", "S3 API"),
]

for source, dest, label, tech in connections:
    factory.add_connection(source, dest, label, tech)
    print(f"  ✓ {source.name} → {dest.name}")

print()
print("=" * 80)

# Generate Pulumi code
print("\n📦 PULUMI CODE")
print("=" * 80)
pulumi_code = factory.generate_pulumi_code()
print(pulumi_code)

# Generate AWS CDK code
print("\n")
print("=" * 80)
print("☁️  AWS CDK CODE")
print("=" * 80)
cdk_code = factory.generate_cdk_code()
print(cdk_code)

# Generate Mermaid diagram
print("\n")
print("=" * 80)
print("📊 MERMAID ARCHITECTURE DIAGRAM")
print("=" * 80)
mermaid_diagram = factory.generate_mermaid_diagram()
print(mermaid_diagram)

# Save all outputs
print("\n")
print("=" * 80)
print("💾 SAVING FILES")
print("=" * 80)

factory.save_pulumi_code("output_pulumi.py")
print("  ✓ output_pulumi.py (Pulumi)")

factory.save_cdk_code("output_cdk.py")
print("  ✓ output_cdk.py (AWS CDK)")

factory.save_mermaid_diagram("output_architecture.md")
print("  ✓ output_architecture.md (Mermaid diagram)")

print()
print("=" * 80)
print("✅ COMPLETE")
print("=" * 80)
print()
print("Summary:")
print(f"  • Components: {len(factory.components)}")
print(f"  • Connections: {len(factory.connections)}")
print(f"  • Outputs: 3 files (Pulumi, CDK, Mermaid)")
print()
print("Next steps:")
print("  • For Pulumi: pulumi up")
print("  • For AWS CDK: cdk deploy")
print("  • View architecture.md for visual diagram")
