# AWS CDK Quick Reference

## Installation

```bash
pip install iac-factory
```

## Basic Usage

```python
from iac_factory import IacFactory, Gateway, Lambda, Rdms

factory = IacFactory(name="MyApp")

# Add components
api = Gateway("API", domain_type="Public", technology="AWS API Gateway")
func = Lambda("Handler", domain_type="Application", technology="AWS Lambda")
db = Rdms("DB", domain_type="Data", technology="PostgreSQL")

factory.add_component(api)
factory.add_component(func)
factory.add_component(db)

# Generate CDK code
factory.save_cdk_code("stack.py")
```

## Component Types

```python
from iac_factory import Gateway, Lambda, Container, Rdms, Cache, Archive

# API Gateway / Load Balancer
gateway = Gateway("API", domain_type="Public", technology="AWS API Gateway")

# Serverless Function
function = Lambda("Handler", domain_type="Application", technology="AWS Lambda")

# Container
container = Container("Service", domain_type="Application", technology="ECS Fargate")

# Database
database = Rdms("DB", domain_type="Data", technology="PostgreSQL")

# Cache
cache = Cache("Cache", domain_type="Data", technology="Redis")

# Storage
archive = Archive("Backup", domain_type="Data", technology="S3 Glacier")
```

## Domain Types

- `"Public"` - Internet-facing components
- `"Web"` - Web presentation layer
- `"Application"` - Business logic layer
- `"Data"` - Data persistence layer

## Connections

```python
factory.add_connection(
    source=api,
    destination=function,
    label="Routes requests",
    technology="HTTPS"
)
```

## Generate All Formats

```python
# Pulumi
factory.save_pulumi_code("pulumi_main.py")

# AWS CDK
factory.save_cdk_code("cdk_stack.py")

# Mermaid Diagram
factory.save_mermaid_diagram("architecture.md")
```

## CDK Construct Mapping

| Component | CDK Construct |
|-----------|---------------|
| Gateway | `apigw.RestApi` |
| Lambda | `lambda_.Function` |
| Container | `ecs.FargateTaskDefinition` |
| Rdms | `rds.DatabaseInstance` |
| Cache | `elasticache.CfnCacheCluster` |
| Archive | `s3.Bucket` |

## Deploy with CDK

```bash
# Initialize
cdk init app --language python

# Install dependencies
pip install -r requirements.txt

# Generate stack
python generate_stack.py

# Deploy
cdk deploy
```

## Common Patterns

### Serverless API

```python
factory = IacFactory(name="ServerlessAPI")

api = Gateway("API", domain_type="Public")
auth = Lambda("Auth", domain_type="Application")
handler = Lambda("Handler", domain_type="Application")
db = Rdms("DB", domain_type="Data")

factory.add_component(api)
factory.add_component(auth)
factory.add_component(handler)
factory.add_component(db)

factory.add_connection(api, auth, "Authenticates", "HTTPS")
factory.add_connection(api, handler, "Routes", "HTTPS")
factory.add_connection(handler, db, "Queries", "SQL")

factory.save_cdk_code("api_stack.py")
```

### Microservices

```python
factory = IacFactory(name="Microservices")

gateway = Gateway("Gateway", domain_type="Public")
user_svc = Container("UserService", domain_type="Application")
order_svc = Container("OrderService", domain_type="Application")
user_db = Rdms("UserDB", domain_type="Data")
order_db = Rdms("OrderDB", domain_type="Data")
cache = Cache("Cache", domain_type="Data")

for c in [gateway, user_svc, order_svc, user_db, order_db, cache]:
    factory.add_component(c)

factory.add_connection(gateway, user_svc, "Routes", "HTTP")
factory.add_connection(gateway, order_svc, "Routes", "HTTP")
factory.add_connection(user_svc, user_db, "Queries", "SQL")
factory.add_connection(order_svc, order_db, "Queries", "SQL")
factory.add_connection(user_svc, cache, "Caches", "Redis")

factory.save_cdk_code("microservices_stack.py")
```

## Tips

1. **Start Simple**: Define components first, add connections later
2. **Use Descriptive Names**: Component names become variable names in CDK
3. **Check Generated Code**: Review and customize the generated CDK code
4. **Add VPC**: Many components need VPC configuration (RDS, ElastiCache, ECS)
5. **Version Control**: Commit both factory definition and generated code

## Resources

- Full Guide: [AWS_CDK_GUIDE.md](AWS_CDK_GUIDE.md)
- Examples: `example_cdk.py`, `cdk_example_full.py`
- AWS CDK Docs: https://docs.aws.amazon.com/cdk/
