# iac-factory Examples

This directory contains working examples demonstrating different use cases.

## Examples

### Basic Examples

- **[example.py](example.py)** - Simple infrastructure definition with basic components

### IaC Tool Examples

- **[example_cdk.py](example_cdk.py)** - Serverless application with AWS CDK output
- **[cdk_example_full.py](cdk_example_full.py)** - Production-ready example with 10+ components

### Comparison Examples

- **[example_comparison.py](example_comparison.py)** - Generate both Pulumi and AWS CDK from the same definition

## Running Examples

All examples can be run directly:

```bash
python examples/example.py
```

Note: Examples demonstrate code generation. To deploy the generated infrastructure, you'll need the appropriate IaC tool installed (Pulumi or AWS CDK).

## Example Structure

Each example follows this pattern:

1. Import iac-factory components
2. Create an IacFactory instance
3. Define infrastructure components
4. Add components to the factory
5. Define connections between components
6. Generate output (Mermaid diagrams, Pulumi code, AWS CDK code)

## Creating Your Own

Use these examples as templates for your own infrastructure definitions. The key is to:

1. Think in terms of architectural components, not cloud resources
2. Define relationships between components
3. Let iac-factory handle the tool-specific code generation
