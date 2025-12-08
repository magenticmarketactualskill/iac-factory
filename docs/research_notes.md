# Research Notes for iac-factory

## MermaidChart Overview

**Website**: https://www.mermaidchart.com

### Key Features:
- **Markdown-style code**: Generate diagrams from text-based markdown syntax
- **AI capabilities**: Build complex visuals from text and data
- **Mermaid JS**: Open-source library for generating portable diagrams
- **Mermaid Whiteboard**: Visual editor for diagram design

### Supported Diagram Types:
- Flowchart
- Sequence Diagram
- Class Diagram
- State Diagram
- Entity Relationship Diagram
- User Journey
- Gantt
- Pie Chart
- Requirement Diagram
- Gitgraph Diagram
- C4 Diagram (relevant for infrastructure)
- Mindmap
- Timeline

### Relevant for iac-factory:
- **C4 Diagram**: Architecture diagrams showing containers, components
- **Flowchart**: Infrastructure flow and connections
- **Entity Relationship Diagram**: Data layer relationships
- Mermaid JS is open-source (82.1k GitHub stars) - can be used programmatically

---

## Pulumi Overview

**Website**: https://www.pulumi.com
**GitHub**: https://github.com/pulumi

(To be researched next)

## Pulumi Overview

**Website**: https://www.pulumi.com
**GitHub**: https://github.com/pulumi

### Key Features:
- **Multi-language support**: TypeScript, Python, Go, C#, Java, YAML
- **Infrastructure as Code**: Write infrastructure using real programming languages
- **Multi-cloud**: Deploy to any cloud provider (AWS, Azure, Google Cloud, Kubernetes)
- **Pulumi Cloud**: Platform for managing infrastructure with secrets, policies, compliance
- **Pulumi ESC**: Centralized secrets and configuration management
- **Pulumi Neo**: AI agent for infrastructure automation
- **Open source**: Core IaC engine is open source (24,290 GitHub stars)

### Architecture Components:
- **Automation API**: Programmatic infrastructure management
- **Registry**: Reusable components and packages
- **Templates**: Golden paths for infrastructure
- **Testing frameworks**: Test infrastructure code
- **Package ecosystems**: Reusable components

### Relevant for iac-factory:
- Python SDK for programmatic infrastructure definition
- CLI for executing infrastructure operations
- Component model for reusable infrastructure patterns
- State management for tracking infrastructure
- Resource graph for understanding dependencies

### Comparison to Terraform:
- Uses real programming languages vs HCL DSL
- Better IDE support, testing, and reusability
- Growing adoption in developer community

---

## Next Steps:
1. Explore Pulumi Python SDK documentation
2. Understand Pulumi component model
3. Research Mermaid JS syntax for C4 diagrams
4. Design class hierarchy for iac-factory

## Mermaid C4 Diagram Syntax

**Documentation**: https://mermaid.js.org/syntax/c4.html

### Overview:
Mermaid C4 diagrams are experimental but compatible with PlantUML C4 syntax. They support five types of architecture diagrams representing different levels of abstraction.

### Supported C4 Diagram Types:
1. **System Context (C4Context)**: Highest level - shows systems and users
2. **Container (C4Container)**: Shows deployable units (apps, databases, microservices)
3. **Component (C4Component)**: Shows components within a container
4. **Dynamic (C4Dynamic)**: Shows runtime behavior and interactions
5. **Deployment (C4Deployment)**: Shows deployment infrastructure

### Key Elements for Infrastructure Diagrams:

**Container Diagram Elements** (most relevant for iac-factory):
- `Container(alias, label, ?techn, ?descr)`: Application/service container
- `ContainerDb(alias, label, ?techn, ?descr)`: Database container
- `ContainerQueue(alias, label, ?techn, ?descr)`: Message queue container
- `Container_Ext(alias, label, ?techn, ?descr)`: External container
- `Container_Boundary(alias, label)`: Logical grouping of containers

**Relationships**:
- `Rel(from, to, label, ?techn)`: Directional relationship
- `BiRel(from, to, label, ?techn)`: Bidirectional relationship
- `Rel_U/D/L/R`: Directional hints (Up/Down/Left/Right)

**Boundaries**:
- `Boundary(alias, label, ?type)`: Generic boundary
- `Enterprise_Boundary(alias, label)`: Enterprise/organization boundary
- `System_Boundary(alias, label)`: System boundary

### Example Syntax:
```mermaid
C4Container
  title Container diagram for System

  Container(web, "Web Application", "React", "User interface")
  ContainerDb(db, "Database", "PostgreSQL", "Stores data")
  Container(api, "API Gateway", "Node.js", "REST API")
  
  Rel(web, api, "Makes API calls", "HTTPS")
  Rel(api, db, "Reads/Writes", "SQL")
```

### Relevant for iac-factory:
- Use **C4Container** diagrams to represent infrastructure components
- Map Gateway → Container
- Map Process/Lambda → Container
- Map Cache/RDMS/Archive → ContainerDb/ContainerQueue
- Use Boundaries to represent domain types (Public/Web/Application/Data)
- Use Rel() to represent Connection objects

---

## iac-factory Design Considerations

Based on research, the package should:

1. **Pulumi Integration**:
   - Extend `pulumi.ComponentResource` for all IaC components
   - Provide Python wrapper around Pulumi CLI
   - Support component registration and output handling

2. **Mermaid Generation**:
   - Generate C4Container diagrams from IacFactory components
   - Map component hierarchy to Mermaid syntax
   - Support domain-based boundaries
   - Render connections as relationships

3. **Class Hierarchy**:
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

4. **Key Features**:
   - Generate Pulumi component code
   - Generate Mermaid C4 diagrams
   - CLI wrapper for Pulumi operations
   - Support for domain types (Public/Web/Application/Data)
