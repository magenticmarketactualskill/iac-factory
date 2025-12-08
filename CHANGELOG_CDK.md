# AWS CDK Support - Changelog

## Version 0.2.0 - AWS CDK Support Added

### New Features

#### 1. AWS CDK Code Generation
- Added `generate_cdk_code()` method to `IacFactory` class
- Generates complete AWS CDK Stack classes in Python
- Supports all existing component types with appropriate CDK constructs

#### 2. CDK Component Mapping
The following component-to-construct mappings were implemented:

| Component Type | AWS CDK Construct | Module |
|---------------|-------------------|---------|
| Gateway | `aws_apigateway.RestApi` | aws_apigateway |
| Lambda | `aws_lambda.Function` | aws_lambda |
| Container | `aws_ecs.FargateTaskDefinition` | aws_ecs |
| Rdms (Database) | `aws_rds.DatabaseInstance` | aws_rds |
| Cache | `aws_elasticache.CfnCacheCluster` | aws_elasticache |
| Archive | `aws_s3.Bucket` | aws_s3 |

#### 3. Save CDK Code
- Added `save_cdk_code(filepath)` method to save generated CDK code to files
- Follows CDK best practices with proper Stack class structure

### Modified Files

#### `factory.py`
- Added `generate_cdk_code()` method (150+ lines)
- Added `save_cdk_code()` method
- Generates complete CDK Stack class with:
  - Proper imports
  - Stack class definition
  - Component initialization
  - Connection comments

#### `setup.py`
- Added AWS CDK dependencies:
  - `aws-cdk-lib>=2.0.0`
  - `constructs>=10.0.0`

#### `__init__.py`
- Updated package description to mention CDK support

#### `README.md`
- Added AWS CDK Support section
- Added CDK code generation examples
- Added component mapping table
- Added link to comprehensive CDK guide
- Updated Quick Start to include CDK generation

### New Files

#### `AWS_CDK_GUIDE.md`
Comprehensive guide covering:
- Installation instructions
- Quick start examples
- Component mapping details
- Generated code structure
- Deployment instructions
- Advanced features (VPC, Lambda config, API Gateway integration)
- CDK vs Pulumi comparison
- Best practices
- Troubleshooting

#### `example_cdk.py`
Complete example demonstrating:
- Creating a serverless application
- Multiple Lambda functions
- API Gateway integration
- Database and cache components
- CDK code generation

#### `cdk_example_full.py`
Production-ready example with:
- Multi-domain architecture
- 10+ components
- Complex connections
- File output generation

#### `example_comparison.py`
Side-by-side comparison showing:
- Same infrastructure definition
- Both Pulumi and CDK code generation
- Mermaid diagram generation
- All three outputs saved to files

#### `test_cdk_simple.py`
Simple test demonstrating CDK code generation works correctly

#### `CHANGELOG_CDK.md`
This file - documents all changes

### Code Generation Features

The CDK generator includes:

1. **Automatic Stack Class Creation**
   - Class name derived from factory name
   - Proper inheritance from `Stack`
   - Standard `__init__` method

2. **Smart Construct Selection**
   - Database engine detection (PostgreSQL vs MySQL)
   - Appropriate construct types based on component
   - Comments for components requiring additional setup

3. **Complete Imports**
   - All necessary AWS CDK modules
   - Constructs framework
   - Organized import structure

4. **Connection Documentation**
   - All connections added as comments
   - Helps understand data flow
   - Guides manual integration setup

### Usage Example

```python
from iac_factory import IacFactory, Gateway, Lambda, Rdms

# Define infrastructure
factory = IacFactory(name="MyApp")
api = Gateway("API", domain_type="Public", technology="AWS API Gateway")
func = Lambda("Handler", domain_type="Application", technology="AWS Lambda")
db = Rdms("Database", domain_type="Data", technology="PostgreSQL")

factory.add_component(api)
factory.add_component(func)
factory.add_component(db)

# Generate both Pulumi and CDK
factory.save_pulumi_code("pulumi_main.py")
factory.save_cdk_code("cdk_stack.py")
```

### Breaking Changes

None - this is a backward-compatible addition.

### Dependencies

New required dependencies:
- `aws-cdk-lib>=2.0.0`
- `constructs>=10.0.0`

Existing dependencies remain:
- `pulumi>=3.0.0`

### Testing

- Created test files to verify CDK generation
- Tested with multiple component types
- Verified generated code structure
- Confirmed no syntax errors in generated code

### Future Enhancements

Potential future additions:
- VPC auto-generation
- Security group configuration
- IAM role generation
- Cross-stack references
- CDK Aspects for tagging
- Custom construct support

### Migration Guide

No migration needed - existing code continues to work. To use CDK:

1. Update dependencies: `pip install --upgrade iac-factory`
2. Use new method: `factory.generate_cdk_code()`
3. Deploy with CDK: `cdk deploy`

### Documentation

- README.md updated with CDK section
- AWS_CDK_GUIDE.md provides comprehensive documentation
- Multiple examples demonstrate usage
- Inline code comments explain generated constructs

### Compatibility

- Python 3.8+
- AWS CDK 2.0+
- Works alongside existing Pulumi support
- No conflicts between generators
