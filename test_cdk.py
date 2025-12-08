"""
Simple test to verify AWS CDK code generation works.
"""
import sys
sys.path.insert(0, '.')

from factory import IacFactory
from components import Gateway, Lambda, Rdms, Cache

# Create a factory
factory = IacFactory(name="TestApp")

# Add components
api = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
func = Lambda("Handler", domain_type="Application", technology="AWS Lambda")
db = Rdms("Database", domain_type="Data", technology="PostgreSQL")
cache = Cache("Cache", domain_type="Data", technology="Redis")

factory.add_component(api)
factory.add_component(func)
factory.add_component(db)
factory.add_component(cache)

# Add connections
factory.add_connection(api, func, "Routes requests", "HTTPS")
factory.add_connection(func, db, "Queries data", "SQL")
factory.add_connection(func, cache, "Caches data", "Redis")

# Test CDK code generation
print("=" * 80)
print("AWS CDK Code Generation Test")
print("=" * 80)
print(factory.generate_cdk_code())
print("\n✓ CDK code generation successful!")
