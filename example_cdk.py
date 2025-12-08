"""
Example demonstrating AWS CDK code generation with iac-factory.
"""
from iac_factory import IacFactory, Gateway, Container, Lambda, Rdms, Cache

# Create a factory for a serverless application
factory = IacFactory(name="ServerlessApp")

# Define components
api_gateway = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
auth_lambda = Lambda("Auth Function", domain_type="Application", technology="AWS Lambda")
user_lambda = Lambda("User Service", domain_type="Application", technology="AWS Lambda")
order_lambda = Lambda("Order Service", domain_type="Application", technology="AWS Lambda")
user_db = Rdms("User Database", domain_type="Data", technology="PostgreSQL")
session_cache = Cache("Session Cache", domain_type="Data", technology="Redis")

# Add components to factory
factory.add_component(api_gateway)
factory.add_component(auth_lambda)
factory.add_component(user_lambda)
factory.add_component(order_lambda)
factory.add_component(user_db)
factory.add_component(session_cache)

# Define connections
factory.add_connection(api_gateway, auth_lambda, "Authenticates requests", "HTTPS")
factory.add_connection(api_gateway, user_lambda, "Routes user requests", "HTTPS")
factory.add_connection(api_gateway, order_lambda, "Routes order requests", "HTTPS")
factory.add_connection(auth_lambda, session_cache, "Validates sessions", "Redis Protocol")
factory.add_connection(user_lambda, user_db, "Queries user data", "SQL")
factory.add_connection(order_lambda, user_db, "Queries order data", "SQL")

# Generate and print AWS CDK code
print("=" * 80)
print("AWS CDK Code:")
print("=" * 80)
print(factory.generate_cdk_code())
print()

# Generate and print Mermaid diagram
print("=" * 80)
print("Mermaid Diagram:")
print("=" * 80)
print(factory.generate_mermaid_diagram())
print()

# Save outputs
factory.save_cdk_code("cdk_app.py")
factory.save_mermaid_diagram("architecture_cdk.md")

print("Files saved:")
print("  - cdk_app.py (AWS CDK code)")
print("  - architecture_cdk.md (Mermaid diagram)")
