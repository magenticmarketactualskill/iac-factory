# iac-factory: Infrastructure as Code Factory Package

**Author**: Manus AI  
**Date**: December 6, 2025  
**Version**: 0.1.0

---

## Executive Summary

The **iac-factory** package is a Python-based solution designed to streamline the creation of Infrastructure as Code (IaC) using Pulumi and to automatically generate corresponding architecture diagrams using Mermaid. This package addresses the common challenge of maintaining consistency between infrastructure code and architectural documentation by providing a unified framework that generates both from a single source of truth.

The package offers a domain-driven approach to infrastructure design, organizing components into logical domains (Public, Web, Application, Data) and supporting common infrastructure patterns through pre-built component classes. By wrapping Pulumi's component model and integrating with Mermaid's C4 diagram syntax, iac-factory enables infrastructure teams to define their architecture once and generate both executable code and visual documentation automatically.

---

## 1. Project Overview

### 1.1 Purpose and Scope

The iac-factory package was developed to provide infrastructure engineers with a simplified, high-level abstraction over Pulumi's Infrastructure as Code framework. The package serves three primary purposes:

1. **Simplify infrastructure definition** through intuitive Python classes that represent common infrastructure components
2. **Generate executable Pulumi code** that can be deployed using the Pulumi CLI
3. **Automatically produce architecture diagrams** in Mermaid C4 format for documentation and communication

The scope of the initial release (v0.1.0) includes support for essential infrastructure components across four architectural domains, with a focus on containerized applications, serverless functions, and data storage systems.

### 1.2 Key Features

The package delivers several key capabilities that distinguish it from direct Pulumi usage:

**Domain-Based Organization**: Components are classified into four architectural domains—Public, Web, Application, and Data—enabling clear separation of concerns and improved architectural clarity. This domain-driven approach aligns with modern microservices and cloud-native architecture patterns.

**Component Abstraction**: Pre-built component classes (Gateway, Container, Lambda, Cache, Rdms, Archive) encapsulate common infrastructure patterns, reducing boilerplate code and enforcing best practices. Each component type includes sensible defaults while remaining customizable through technology specifications.

**Automatic Diagram Generation**: The factory automatically generates Mermaid C4 Container diagrams that accurately reflect the defined infrastructure, including domain boundaries, component relationships, and technology choices. This ensures that documentation remains synchronized with the actual infrastructure definition.

**Connection Modeling**: Explicit connection objects capture the relationships between components, including the communication protocol and purpose. This metadata enriches both the generated code and diagrams, providing valuable context for understanding system interactions.

---

## 2. Architecture and Design

### 2.1 Class Hierarchy

The package implements a well-structured class hierarchy that promotes code reuse and extensibility. The following diagram illustrates the inheritance relationships:

```mermaid
classDiagram
    class IacBase {
        <<abstract>>
        +name: str
        +domain_type: str
        +get_component_type()
        +get_technology()
        +get_description()
        +to_mermaid_alias()
    }
    
    class Gateway {
        +technology: str
    }
    
    class Process {
        <<abstract>>
    }
    
    class Container {
        +technology: str
    }
    
    class Lambda {
        +technology: str
    }
    
    class Store {
        <<abstract>>
    }
    
    class Cache {
        +technology: str
    }
    
    class Rdms {
        +technology: str
    }
    
    class Archive {
        +technology: str
    }
    
    class Connection {
        +source: IacBase
        +destination: IacBase
        +label: str
        +technology: str
        +to_mermaid_rel()
    }
    
    class IacFactory {
        +name: str
        +components: list
        +connections: list
        +add_component()
        +add_connection()
        +generate_mermaid_diagram()
        +generate_pulumi_code()
    }

    IacBase <|-- Gateway
    IacBase <|-- Process
    IacBase <|-- Store
    Process <|-- Container
    Process <|-- Lambda
    Store <|-- Cache
    Store <|-- Rdms
    Store <|-- Archive
    
    IacFactory o-- IacBase
    IacFactory o-- Connection
    Connection --> IacBase : source
    Connection --> IacBase : destination
```

### 2.2 Component Design Patterns

The architecture employs several design patterns to ensure maintainability and extensibility:

**Abstract Base Classes**: The `IacBase`, `Process`, and `Store` classes serve as abstract base classes, defining the contract that all concrete components must fulfill. This ensures consistency across component types while allowing for specialized behavior.

**Template Method Pattern**: The base classes define the overall structure of component behavior through abstract methods like `get_component_type()` and `get_technology()`, which concrete classes implement with specific details.

**Factory Pattern**: The `IacFactory` class implements the factory pattern, serving as a centralized point for creating and managing infrastructure components and their relationships.

**Composition**: The factory uses composition to aggregate components and connections, rather than inheritance, providing flexibility in how infrastructure is assembled.

### 2.3 Domain Model

The package organizes infrastructure components into four architectural domains, each serving a distinct purpose in the overall system architecture:

| Domain | Purpose | Typical Components | Example Technologies |
|--------|---------|-------------------|---------------------|
| **Public** | Internet-facing entry points | API Gateways, Load Balancers | AWS API Gateway, CloudFront, NGINX |
| **Web** | User interface and presentation | Web Servers, Frontend Applications | Rect, Juris.js, Vue.js, Static Sites |
| **Application** | Business logic and processing | Microservices, APIs, Functions | Node.js, Python, Java Services |
| **Data** | Data persistence and caching | Databases, Caches, Archives | PostgreSQL, Redis, S3 |

This domain-based organization provides several benefits. First, it creates clear architectural boundaries that align with common cloud architecture patterns. Second, it facilitates the generation of well-organized diagrams where components are grouped by their architectural role. Third, it supports governance and security policies that can be applied at the domain level.

---

## 3. Implementation Details

### 3.1 Core Modules

The package is organized into five core modules, each with a specific responsibility:

**base.py**: Defines the `IacBase` abstract class, which serves as the foundation for all infrastructure components. This module includes validation logic for domain types and utility methods for generating Mermaid-compatible identifiers.

**components.py**: Implements the concrete component classes (`Gateway`, `Container`, `Lambda`, `Cache`, `Rdms`, `Archive`) that represent specific infrastructure resource types. Each class encapsulates the knowledge of how to represent that component type in both Pulumi and Mermaid formats.

**connection.py**: Defines the `Connection` class, which models the relationships between components. Connections capture not only the source and destination but also the purpose (label) and technology used for communication.

**factory.py**: Implements the `IacFactory` orchestrator class, which manages the collection of components and connections and provides methods for generating outputs. This module contains the core logic for translating the component model into Mermaid diagrams and Pulumi code.

**__init__.py**: Exposes the public API of the package, making the key classes easily importable by users.

### 3.2 Code Generation

The package generates two primary outputs: Mermaid diagrams and Pulumi code.

**Mermaid Diagram Generation**: The `generate_mermaid_diagram()` method produces C4 Container diagrams by iterating through the components and grouping them by domain. Each domain becomes a boundary in the diagram, and components are rendered using appropriate Mermaid element types (Container, ContainerDb, ContainerQueue) based on their component type. Connections are rendered as Rel() statements with labels and technology specifications.

**Pulumi Code Generation**: The `generate_pulumi_code()` method produces Python code that uses Pulumi's `ComponentResource` class. While the current implementation generates basic component declarations, this provides a foundation for future enhancements that could generate fully-functional Pulumi programs with actual resource provisioning logic.

### 3.3 Technology Stack

The package is built using the following technologies:

- **Python 3.8+**: Core programming language, chosen for its widespread use in DevOps and infrastructure automation
- **Pulumi SDK**: Foundation for infrastructure as code capabilities
- **Mermaid**: Diagram generation using C4 model syntax
- **setuptools**: Package distribution and installation

---

## 4. Usage Examples

### 4.1 Basic Usage

The following example demonstrates the typical workflow for using iac-factory:

```python
from iac_factory import IacFactory, Gateway, Container, Rdms

# Initialize the factory
factory = IacFactory(name="E-Commerce Platform")

# Define components
api_gateway = Gateway("API Gateway", domain_type="Public")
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

# Generate outputs
factory.save_mermaid_diagram("architecture.md")
factory.save_pulumi_code("infrastructure.py")
```

### 4.2 Advanced Scenarios

The package supports more complex infrastructure patterns through composition:

**Multi-Tier Architecture**: Define separate components for each tier (presentation, business logic, data) and connect them appropriately.

**Microservices**: Create multiple Container or Lambda components representing different services, with connections showing inter-service communication.

**Hybrid Cloud**: Use different technology specifications to indicate components deployed across multiple cloud providers.

---

## 5. Generated Outputs

### 5.1 Mermaid C4 Diagrams

The package generates C4 Container diagrams that provide a clear visual representation of the infrastructure architecture. The diagrams include:

- **Domain boundaries** grouping related components
- **Component boxes** showing name, technology, and description
- **Relationship arrows** indicating data flow and communication protocols

Example output:

```mermaid
C4Container
  title Container diagram for Sample Web App

  Boundary(boundary_public, "Public Domain") {
    Container(api_gateway, "api-gateway", "AWS API Gateway", "Gateway in Public domain")
  }

  Boundary(boundary_application, "Application Domain") {
    Container(auth_service, "auth-service", "Node.js", "Container in Application domain")
  }

  Boundary(boundary_data, "Data Domain") {
    ContainerDb(user_db, "user-db", "PostgreSQL", "Database in Data domain")
  }

  Rel(api_gateway, auth_service, "Routes auth requests", "HTTP")
  Rel(auth_service, user_db, "Reads/writes user data", "SQL")
```

### 5.2 Pulumi Code

The generated Pulumi code provides a starting point for infrastructure deployment. Each component is represented as a `ComponentResource` with appropriate metadata:

```python
"""
Pulumi infrastructure code for Sample Web App
Generated by iac-factory
"""
import pulumi
import pulumi_aws as aws

# Gateway: api-gateway
# Domain: Public
# Technology: AWS API Gateway
api_gateway = pulumi.ComponentResource(
    "Gateway",
    "api-gateway",
    None,
    pulumi.ResourceOptions()
)
```

---

## 6. Future Enhancements

Several potential enhancements could extend the capabilities of iac-factory:

**Enhanced Pulumi Integration**: Generate complete Pulumi programs with actual resource provisioning logic, including VPCs, security groups, and cloud-specific resources.

**CLI Tool**: Develop a command-line interface for generating infrastructure from YAML or JSON configuration files.

**Additional Component Types**: Add support for message queues, event buses, CDNs, and other common infrastructure patterns.

**Diagram Customization**: Support for custom styling, layout hints, and diagram annotations.

**Validation and Linting**: Implement validation rules to check for common architectural anti-patterns or security issues.

**Multi-Cloud Support**: Extend component definitions to support multiple cloud providers with provider-specific implementations.

---

## 7. Package Structure

The final package includes the following files:

```
iac-factory/
├── iac_factory/
│   ├── __init__.py          # Public API exports
│   ├── base.py              # IacBase abstract class
│   ├── components.py        # Component implementations
│   ├── connection.py        # Connection class
│   └── factory.py           # IacFactory orchestrator
├── setup.py                 # Package installation configuration
├── README.md                # User documentation
├── example.py               # Usage example
├── architecture_diagram.md  # Generated diagram example
└── infrastructure.py        # Generated Pulumi code example
```

---

## 8. Installation and Usage

### 8.1 Installation

The package can be installed using pip:

```bash
pip install iac-factory
```

For development installation:

```bash
git clone <repository-url>
cd iac-factory
pip install -e .
```

### 8.2 Running the Example

The included example demonstrates the package capabilities:

```bash
python example.py
```

This generates two files:
- `architecture_diagram.md`: Mermaid diagram in markdown format
- `infrastructure.py`: Pulumi code for deployment

---

## 9. Conclusion

The iac-factory package provides a powerful abstraction layer over Pulumi that simplifies infrastructure definition while maintaining the flexibility and power of Infrastructure as Code. By combining code generation with automatic diagram creation, it addresses the common challenge of keeping infrastructure documentation synchronized with actual deployments.

The domain-based organization and component abstraction make it easier for teams to adopt consistent architectural patterns, while the generated Mermaid diagrams facilitate communication between technical and non-technical stakeholders. The package serves as a foundation that can be extended with additional component types, cloud providers, and code generation capabilities as infrastructure needs evolve.

---

## References

1. [Pulumi Documentation](https://www.pulumi.com/docs/) - Infrastructure as Code platform
2. [Mermaid C4 Diagrams](https://mermaid.js.org/syntax/c4.html) - C4 diagram syntax reference
3. [C4 Model](https://c4model.com/) - Software architecture diagramming approach
4. [Pulumi Component Resources](https://www.pulumi.com/docs/iac/concepts/components/) - Component resource documentation
