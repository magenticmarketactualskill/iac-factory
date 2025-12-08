# iac-factory Package Architecture

This document outlines the architecture and class hierarchy for the `iac-factory` Python package. The package is designed to simplify the creation of Infrastructure as Code (IaC) components using Pulumi and to generate corresponding architecture diagrams using Mermaid.

## 1. Core Concepts

The `iac-factory` package is built around three core concepts:

*   **IaC Components**: These are Python classes that represent different types of infrastructure resources, such as gateways, compute processes, and data stores. These classes are wrappers around Pulumi's `ComponentResource` and provide a simplified interface for creating and configuring infrastructure.
*   **Connections**: These define the relationships between IaC components, representing data flow or dependencies.
*   **Factory**: The `IacFactory` is the central orchestrator that manages the collection of IaC components and their connections. It is responsible for generating the Pulumi code and the Mermaid diagrams.

## 2. Class Hierarchy

The following class diagram illustrates the inheritance structure of the `iac-factory` components.

```mermaid
classDiagram
    class IacBase {
        <<abstract>>
        +name: str
        +domain_type: str
    }
    class Gateway {
        +IacBase
    }
    class Process {
        <<abstract>>
        +IacBase
    }
    class Container {
        +Process
    }
    class Lambda {
        +Process
    }
    class Store {
        <<abstract>>
        +IacBase
    }
    class Cache {
        +Store
    }
    class Rdms {
        +Store
    }
    class Archive {
        +Store
    }
    class Connection {
        +source: IacBase
        +destination: IacBase
    }
    class IacFactory {
        +components: list[IacBase]
        +connections: list[Connection]
        +generate_pulumi_code()
        +generate_mermaid_diagram()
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
```

## 3. Class Definitions

### 3.1. `IacBase` (Abstract Base Class)

This is the abstract base class for all IaC components. It defines the common attributes that all components must have.

*   **Attributes**:
    *   `name` (str): The unique name of the component.
    *   `domain_type` (str): The domain to which the component belongs (e.g., "Public", "Web", "Application", "Data"). This is used for grouping components in the Mermaid diagram.

### 3.2. Component Classes

These classes inherit from `IacBase` and represent specific types of infrastructure resources.

*   `Gateway(IacBase)`: Represents an API gateway or load balancer.
*   `Process(IacBase)` (Abstract): Represents a compute process.
    *   `Container(Process)`: Represents a containerized application (e.g., Docker).
    *   `Lambda(Process)`: Represents a serverless function.
*   `Store(IacBase)` (Abstract): Represents a data store.
    *   `Cache(Store)`: Represents an in-memory cache (e.g., Redis).
    *   `Rdms(Store)`: Represents a relational database management system (e.g., PostgreSQL).
    *   `Archive(Store)`: Represents an archival storage system (e.g., AWS S3 Glacier).

### 3.3. `Connection`

This class represents a connection between two `IacBase` components.

*   **Attributes**:
    *   `source` (IacBase): The source component of the connection.
    *   `destination` (IacBase): The destination component of the connection.

### 3.4. `IacFactory`

This is the main class that orchestrates the generation of the IaC code and diagrams.

*   **Attributes**:
    *   `components` (list[IacBase]): A list of all the IaC components in the infrastructure.
    *   `connections` (list[Connection]): A list of all the connections between the components.
*   **Methods**:
    *   `add_component(component: IacBase)`: Adds a component to the factory.
    *   `add_connection(source: IacBase, destination: IacBase)`: Adds a connection between two components.
    *   `generate_pulumi_code() -> str`: Generates the Python code for the Pulumi components.
    *   `generate_mermaid_diagram() -> str`: Generates the Mermaid C4 Container diagram syntax.

## 4. Workflow

The typical workflow for using the `iac-factory` package will be as follows:

1.  Instantiate an `IacFactory` object.
2.  Create instances of the desired IaC component classes (e.g., `Gateway`, `Container`, `Rdms`).
3.  Add the components to the factory using the `add_component()` method.
4.  Define the connections between the components using the `add_connection()` method.
5.  Call the `generate_pulumi_code()` method to get the Pulumi Python code.
6.  Call the `generate_mermaid_diagram()` method to get the Mermaid diagram syntax.
7.  The generated Pulumi code can then be used with the Pulumi CLI to provision the infrastructure.
8.  The generated Mermaid syntax can be used to render a C4 architecture diagram.
