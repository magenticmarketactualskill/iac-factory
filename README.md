# iac-factory

A Python package for defining cloud infrastructure once and generating multiple Infrastructure as Code (IaC) outputs.

## Overview

**iac-factory** provides a unified way to define infrastructure components that can be exported to multiple formats:

- **Component-based architecture**: Define infrastructure using reusable, typed components
- **Multiple IaC outputs**: Generate code for different IaC tools from a single definition
- **Visual documentation**: Automatically generate C4 Container diagrams with Mermaid
- **Domain-driven design**: Organize components by architectural domain (Public, Web, Application, Data)

## Installation

```bash
pip install iac-factory
```

## Quick Start

```python
from iac_factory import IacFactory, Gateway, Container, Rdms

# Create a factory
factory = IacFactory(name="E-Commerce Platform")

# Define components
api_gateway = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
web_app = Container("Web Application", domain_type="Web", technology="Juris.js")
api_service = Container("API Service", domain_type="Application", technology="Node.js")
database = Rdms("User Database", domain_type="Data", technology="PostgreSQL")

# Add components to factory
factory.add_component(api_gateway)
factory.add_component(web_app)
factory.add_component(api_service)
factory.add_component(database)

# Define connections
factory.add_connection(web_app, api_gateway, "Makes API calls", "HTTPS")
factory.add_connection(api_gateway, api_service, "Routes requests", "HTTP")
factory.add_connection(api_service, database, "Queries data", "SQL")

# Generate outputs in different formats
factory.save_mermaid_diagram("architecture.md")  # Visual documentation
factory.save_pulumi_code("pulumi_main.py")       # Pulumi IaC
factory.save_cdk_code("cdk_stack.py")            # AWS CDK IaC
```

## Components

### Base Classes

- **IacBase**: Abstract base class for all components
  - Properties: `name`, `domain_type`
  - Methods: `get_component_type()`, `get_technology()`, `get_description()`

### Component Types

#### Gateway
Represents API gateways and load balancers.

```python
gateway = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
```

#### Process Components
- **Container**: Containerized applications (Docker, Kubernetes)
- **Lambda**: Serverless functions (AWS Lambda, Azure Functions)

```python
container = Container("Web App", domain_type="Application", technology="Docker")
lambda_fn = Lambda("Image Processor", domain_type="Application", technology="AWS Lambda")
```

#### Store Components
- **Cache**: In-memory caches (Redis, Memcached)
- **Rdms**: Relational databases (PostgreSQL, MySQL)
- **Archive**: Archival storage (S3 Glacier, Azure Archive)

```python
cache = Cache("Session Cache", domain_type="Data", technology="Redis")
database = Rdms("User DB", domain_type="Data", technology="PostgreSQL")
archive = Archive("Backup Storage", domain_type="Data", technology="S3 Glacier")
```

### Connections

Define relationships between components:

```python
factory.add_connection(
    source=web_app,
    destination=api_service,
    label="Makes API calls",
    technology="HTTPS"
)
```

## Domain Types

Components are organized into four domain types:

- **Public**: Internet-facing components (gateways, CDNs)
- **Web**: Web presentation layer (web servers, frontends)
- **Application**: Business logic layer (APIs, services)
- **Data**: Data persistence layer (databases, caches)

## Output Formats

Define your infrastructure once, export to multiple formats:

### Visual Documentation (Mermaid)

```mermaid
C4Container
  title Container diagram for E-Commerce Platform

  Boundary(boundary_public, "Public Domain") {
    Container(API_Gateway, "API Gateway", "AWS API Gateway", "Gateway in Public domain")
  }

  Boundary(boundary_application, "Application Domain") {
    Container(API_Service, "API Service", "Node.js", "Container in Application domain")
  }

  Boundary(boundary_data, "Data Domain") {
    ContainerDb(User_Database, "User Database", "PostgreSQL", "Database in Data domain")
  }

  Rel(API_Gateway, API_Service, "Routes requests", "HTTP")
  Rel(API_Service, User_Database, "Queries data", "SQL")
```

### Infrastructure as Code

Export to Pulumi, AWS CDK, or other IaC tools. See [IaC Tool Integration](docs/IAC_TOOLS.md) for details.

## Class Hierarchy

```
IacBase (abstract)
├── Gateway
├── Process (abstract)
│   ├── Container
│   └── Lambda
└── Store (abstract)
    ├── Cache
    ├── Rdms
    └── Archive

Connection (stores source/destination IacBase)

IacFactory (orchestrator)
├── components: List[IacBase]
└── connections: List[Connection]
```

## Supported IaC Tools

| Component | Pulumi | AWS CDK |
|-----------|--------|---------|
| Gateway | `ComponentResource` | `aws_apigateway.RestApi` |
| Lambda | `ComponentResource` | `aws_lambda.Function` |
| Container | `ComponentResource` | `aws_ecs.FargateTaskDefinition` |
| Database | `ComponentResource` | `aws_rds.DatabaseInstance` |
| Cache | `ComponentResource` | `aws_elasticache.CfnCacheCluster` |
| Archive | `ComponentResource` | `aws_s3.Bucket` |

## Why iac-factory?

**Single Source of Truth**: Define your infrastructure architecture once using high-level components, then generate code for different IaC tools. This approach:

- Reduces duplication across teams using different tools
- Makes it easier to migrate between IaC platforms
- Provides consistent architecture documentation
- Enables infrastructure design before implementation details

## Documentation

- **[docs/](docs/)** - Architecture, IaC tool integration, and design guides
- **[examples/](examples/)** - Working code examples

## Learn More

- [Component Reference](#components) - Available component types
- [IaC Tool Integration](docs/IAC_TOOLS.md) - Pulumi and AWS CDK usage
- [Architecture Guide](docs/ARCHITECTURE.md) - System design and patterns

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Manus AI
