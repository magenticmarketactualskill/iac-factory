# Getting Started with iac-factory

## Installation

```bash
pip install iac-factory
```

## Core Concept

iac-factory uses a **component-based approach** to infrastructure definition. Instead of writing tool-specific code directly, you:

1. Define infrastructure using high-level components
2. Organize components by architectural domain
3. Define relationships between components
4. Generate tool-specific code (Pulumi, AWS CDK, etc.)
5. Generate visual documentation automatically

## Your First Infrastructure

```python
from iac_factory import IacFactory, Gateway, Container, Rdms

# 1. Create a factory
factory = IacFactory(name="My First App")

# 2. Define components
api = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
app = Container("Web App", domain_type="Application", technology="Docker")
db = Rdms("Database", domain_type="Data", technology="PostgreSQL")

# 3. Add components
factory.add_component(api)
factory.add_component(app)
factory.add_component(db)

# 4. Define connections
factory.add_connection(api, app, "Routes requests", "HTTPS")
factory.add_connection(app, db, "Queries data", "SQL")

# 5. Generate outputs
factory.save_mermaid_diagram("architecture.md")
factory.save_pulumi_code("pulumi_main.py")
factory.save_cdk_code("cdk_stack.py")
```

## Component Types

### Gateway
API gateways, load balancers, and entry points:
```python
Gateway("API", domain_type="Public", technology="AWS API Gateway")
```

### Process Components

**Container** - Containerized applications:
```python
Container("Service", domain_type="Application", technology="Docker")
```

**Lambda** - Serverless functions:
```python
Lambda("Function", domain_type="Application", technology="AWS Lambda")
```

### Store Components

**Rdms** - Relational databases:
```python
Rdms("Database", domain_type="Data", technology="PostgreSQL")
```

**Cache** - In-memory caches:
```python
Cache("Cache", domain_type="Data", technology="Redis")
```

**Archive** - Long-term storage:
```python
Archive("Backup", domain_type="Data", technology="S3 Glacier")
```

## Domain Types

Organize components by architectural layer:

- **Public** - Internet-facing (gateways, CDNs)
- **Web** - Presentation layer (web servers, frontends)
- **Application** - Business logic (APIs, services)
- **Data** - Persistence layer (databases, caches)

## Connections

Define how components interact:

```python
factory.add_connection(
    source=component_a,
    destination=component_b,
    label="Description of interaction",
    technology="Protocol or method"
)
```

## Output Formats

### Mermaid Diagrams
Visual C4 Container diagrams for documentation:
```python
factory.save_mermaid_diagram("architecture.md")
```

### Pulumi Code
Multi-cloud IaC with Python:
```python
factory.save_pulumi_code("__main__.py")
```

### AWS CDK Code
AWS-native IaC with Python:
```python
factory.save_cdk_code("stack.py")
```

## Next Steps

1. **Explore Examples**: Check the [examples/](../examples/) directory
2. **Learn IaC Tools**: Read [IAC_TOOLS.md](IAC_TOOLS.md) for deployment guides
3. **Understand Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md) for design patterns
4. **Build Your Infrastructure**: Start with a simple app and expand

## Common Patterns

### Serverless API
```python
factory = IacFactory(name="Serverless API")

api = Gateway("API", domain_type="Public")
auth = Lambda("Auth", domain_type="Application")
handler = Lambda("Handler", domain_type="Application")
db = Rdms("DB", domain_type="Data")

# Add and connect...
```

### Microservices
```python
factory = IacFactory(name="Microservices")

gateway = Gateway("Gateway", domain_type="Public")
user_svc = Container("UserService", domain_type="Application")
order_svc = Container("OrderService", domain_type="Application")
user_db = Rdms("UserDB", domain_type="Data")
order_db = Rdms("OrderDB", domain_type="Data")

# Add and connect...
```

### Three-Tier Web App
```python
factory = IacFactory(name="Web App")

cdn = Gateway("CDN", domain_type="Public")
web = Container("Frontend", domain_type="Web")
api = Container("Backend", domain_type="Application")
db = Rdms("Database", domain_type="Data")
cache = Cache("Cache", domain_type="Data")

# Add and connect...
```

## Tips

1. **Start Simple**: Begin with a few components, add complexity gradually
2. **Think Architecture First**: Focus on components and relationships, not cloud resources
3. **Use Descriptive Names**: Component names become variable names in generated code
4. **Review Generated Code**: Always review before deploying
5. **Version Control**: Commit both factory definitions and generated code

## Troubleshooting

### Import Errors
```bash
pip install iac-factory
```

### Component Not Found
Check that you're importing from `iac_factory`:
```python
from iac_factory import IacFactory, Gateway, Lambda, Rdms
```

### Invalid Domain Type
Use one of: `"Public"`, `"Web"`, `"Application"`, `"Data"`

## Resources

- [Main README](../README.md)
- [Examples](../examples/)
- [IaC Tools Guide](IAC_TOOLS.md)
- [Architecture Guide](ARCHITECTURE.md)
