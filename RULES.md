# iac-factory Rules and Validation

This document defines the rules, constraints, and validation logic for iac-factory components.

## Overview

Rules ensure that infrastructure definitions are valid, consistent, and follow best practices before code generation. The rules system provides:

- **Component validation**: Ensure components are properly configured
- **Connection validation**: Verify relationships between components are valid
- **Domain rules**: Enforce architectural patterns and best practices
- **Custom rules**: Define project-specific constraints

## Rule Categories

### 1. Component Rules

#### Required Properties
- All components must have a unique `name`
- All components must have a valid `domain_type` (Public, Web, Application, Data)
- All components must specify a `technology`

#### Naming Conventions
- Component names must be alphanumeric with spaces, hyphens, or underscores
- Component names must be between 1-100 characters
- Component names must be unique within a factory

#### Domain Constraints
- **Public domain**: Gateway components only
- **Web domain**: Container components (web servers, frontends)
- **Application domain**: Container, Lambda components
- **Data domain**: Rdms, Cache, Archive components

### 2. Connection Rules

#### Valid Connections
Connections must follow logical architectural patterns:

| Source Domain | Destination Domain | Valid |
|---------------|-------------------|-------|
| Public | Web | ✅ |
| Public | Application | ✅ |
| Web | Application | ✅ |
| Application | Data | ✅ |
| Data | Application | ⚠️ (Warning) |
| Data | Data | ✅ |
| Application | Public | ❌ |
| Data | Public | ❌ |
| Data | Web | ❌ |

#### Connection Properties
- Connections must have a descriptive `label`
- Connections must specify a `technology` (protocol/method)
- Source and destination must be different components
- Circular dependencies should be avoided (warning)

### 3. Architecture Rules

#### Layered Architecture
- Public layer should not depend on internal layers
- Data layer should not directly connect to Public or Web layers
- Each layer should have clear responsibilities

#### Component Limits
- Maximum 50 components per factory (warning at 30)
- Maximum 100 connections per factory (warning at 50)
- Maximum 10 connections per component (warning at 5)

#### Technology Compatibility
- Database connections should use SQL, NoSQL, or database-specific protocols
- Cache connections should use Redis Protocol, Memcached, or similar
- API connections should use HTTP, HTTPS, REST, GraphQL, or gRPC

### 4. Best Practices

#### Security
- Public-facing components should use HTTPS
- Database connections should be encrypted
- Sensitive data should not be in component names

#### Performance
- Avoid excessive connection chains (max depth: 5)
- Cache should be between Application and Data layers
- Consider using CDN for static content

#### Maintainability
- Use descriptive component names
- Document connection purposes with clear labels
- Group related components by domain

## Rule Implementation

### Validation Levels

**ERROR**: Must be fixed before code generation
- Invalid domain type
- Duplicate component names
- Missing required properties
- Invalid connection (Application → Public)

**WARNING**: Should be reviewed but allows generation
- Too many components (>30)
- Unusual connection patterns
- Missing technology specifications
- Circular dependencies

**INFO**: Suggestions for improvement
- Consider adding cache layer
- Consider using CDN
- Component naming suggestions

### Validation Methods

```python
# Validate a single component
component.validate()

# Validate entire factory
factory.validate()

# Get validation report
report = factory.get_validation_report()
```

## Custom Rules

Projects can define custom rules by extending the base rule classes:

```python
from iac_factory.rules import ComponentRule, ConnectionRule

class CustomComponentRule(ComponentRule):
    def validate(self, component):
        # Custom validation logic
        pass

class CustomConnectionRule(ConnectionRule):
    def validate(self, connection):
        # Custom validation logic
        pass

# Register custom rules
factory.add_rule(CustomComponentRule())
factory.add_rule(CustomConnectionRule())
```

## Rule Configuration

Rules can be configured via a `.iac-factory-rules.yaml` file:

```yaml
rules:
  component:
    max_name_length: 100
    enforce_naming_convention: true
    allowed_technologies:
      - AWS
      - Azure
      - GCP
  
  connection:
    require_labels: true
    require_technology: true
    warn_on_circular: true
  
  architecture:
    max_components: 50
    max_connections: 100
    max_component_connections: 10
    enforce_layered: true
  
  custom:
    - name: "require-vpc"
      type: "component"
      condition: "domain_type == 'Data'"
      message: "Data components should specify VPC"
```

## Validation Examples

### Valid Configuration

```python
factory = IacFactory(name="MyApp")

# Valid components
api = Gateway("API Gateway", domain_type="Public", technology="AWS API Gateway")
app = Container("Web App", domain_type="Application", technology="Docker")
db = Rdms("Database", domain_type="Data", technology="PostgreSQL")

factory.add_component(api)
factory.add_component(app)
factory.add_component(db)

# Valid connections
factory.add_connection(api, app, "Routes requests", "HTTPS")
factory.add_connection(app, db, "Queries data", "SQL")

# Validate
factory.validate()  # ✅ Passes
```

### Invalid Configuration

```python
factory = IacFactory(name="MyApp")

# Invalid: Application connecting to Public
api = Gateway("API", domain_type="Public", technology="AWS API Gateway")
app = Container("App", domain_type="Application", technology="Docker")

factory.add_component(api)
factory.add_component(app)

# Invalid connection direction
factory.add_connection(app, api, "Invalid", "HTTP")  # ❌ Error

# Validate
factory.validate()  # Raises ValidationError
```

## Rule Enforcement

### Strict Mode
In strict mode, any ERROR prevents code generation:

```python
factory = IacFactory(name="MyApp", strict=True)
# ... add components ...
factory.validate()  # Raises exception on any error
factory.generate_cdk_code()  # Only runs if validation passes
```

### Permissive Mode
In permissive mode, warnings are logged but generation continues:

```python
factory = IacFactory(name="MyApp", strict=False)
# ... add components ...
factory.validate()  # Logs warnings, continues on errors
factory.generate_cdk_code()  # Generates with warnings
```

## Validation Report

Get a detailed validation report:

```python
report = factory.get_validation_report()

print(f"Errors: {len(report.errors)}")
print(f"Warnings: {len(report.warnings)}")
print(f"Info: {len(report.info)}")

for error in report.errors:
    print(f"ERROR: {error.message} at {error.location}")

for warning in report.warnings:
    print(f"WARNING: {warning.message} at {warning.location}")
```

## Integration with CI/CD

Validate infrastructure definitions in CI/CD pipelines:

```bash
# Validate before deployment
python -m iac_factory.validate infrastructure.py

# Exit code 0 = valid, 1 = errors found
```

## Rule Development Guidelines

When creating custom rules:

1. **Be Specific**: Clear error messages with actionable guidance
2. **Be Consistent**: Follow existing rule patterns
3. **Be Helpful**: Suggest fixes, not just problems
4. **Be Performant**: Rules run on every validation
5. **Be Testable**: Include unit tests for custom rules

## Future Enhancements

Planned rule features:

- [ ] Cost estimation rules
- [ ] Security compliance rules (CIS, NIST)
- [ ] Performance optimization suggestions
- [ ] Multi-region deployment rules
- [ ] Disaster recovery validation
- [ ] Auto-fix capabilities for common issues

## References

- [Component Reference](README.md#components)
- [Architecture Guide](docs/ARCHITECTURE.md)
- [Best Practices](docs/IAC_TOOLS.md#best-practices)

## Contributing

To contribute new rules:

1. Define the rule in this document
2. Implement validation logic
3. Add tests
4. Update documentation
5. Submit pull request

---

**Note**: Rules are designed to help, not hinder. They can be customized or disabled based on project needs.
