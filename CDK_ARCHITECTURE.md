# AWS CDK Support Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     iac-factory Package                      │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Component Definitions                      │ │
│  │  Gateway, Lambda, Container, Rdms, Cache, Archive      │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│                            ▼                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                   IacFactory                            │ │
│  │  • add_component()                                      │ │
│  │  • add_connection()                                     │ │
│  │  • generate_pulumi_code()    ← Existing                │ │
│  │  • generate_cdk_code()       ← NEW                     │ │
│  │  • generate_mermaid_diagram() ← Existing               │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│              ┌─────────────┼─────────────┐                  │
│              ▼             ▼             ▼                   │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │   Pulumi     │ │   AWS CDK    │ │   Mermaid    │       │
│  │   Output     │ │   Output     │ │   Diagram    │       │
│  │              │ │   (NEW)      │ │              │       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

## Component to CDK Construct Mapping

```
iac-factory Component          AWS CDK Construct
─────────────────────────────────────────────────────────────
Gateway                    →   aws_apigateway.RestApi
  • API Gateway                • REST API endpoint
  • Load Balancer              • HTTP/HTTPS routing

Lambda                     →   aws_lambda.Function
  • Serverless function        • Python 3.11 runtime
  • Event-driven compute       • Code from asset

Container                  →   aws_ecs.FargateTaskDefinition
  • Docker container           • Serverless containers
  • Microservices              • Auto-scaling

Rdms                       →   aws_rds.DatabaseInstance
  • PostgreSQL                 • Managed database
  • MySQL                      • Multi-AZ support

Cache                      →   aws_elasticache.CfnCacheCluster
  • Redis                      • In-memory cache
  • Memcached                  • High performance

Archive                    →   aws_s3.Bucket
  • S3 Glacier                 • Object storage
  • Long-term storage          • Lifecycle policies
```

## Code Generation Flow

```
User Code:
┌─────────────────────────────────────────────────────┐
│ from iac_factory import IacFactory, Gateway, Lambda │
│                                                      │
│ factory = IacFactory(name="MyApp")                  │
│ api = Gateway("API", ...)                           │
│ func = Lambda("Handler", ...)                       │
│                                                      │
│ factory.add_component(api)                          │
│ factory.add_component(func)                         │
│ factory.add_connection(api, func, ...)              │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│         factory.generate_cdk_code()                  │
│                                                      │
│  1. Create Stack class structure                    │
│  2. Add imports (aws_cdk, constructs)               │
│  3. Map components to CDK constructs                │
│  4. Generate __init__ method                        │
│  5. Add component initialization code               │
│  6. Include connection comments                     │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
Generated CDK Code:
┌─────────────────────────────────────────────────────┐
│ from aws_cdk import Stack, aws_apigateway, ...      │
│ from constructs import Construct                    │
│                                                      │
│ class MyAppStack(Stack):                            │
│     def __init__(self, scope, construct_id, ...):   │
│         super().__init__(scope, construct_id, ...)  │
│                                                      │
│         self.API = apigw.RestApi(...)               │
│         self.Handler = lambda_.Function(...)        │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
                   cdk deploy
```

## File Structure

```
iac-factory/
│
├── Core Package
│   ├── __init__.py              (updated)
│   ├── base.py                  (unchanged)
│   ├── components.py            (unchanged)
│   ├── connection.py            (unchanged)
│   ├── factory.py               (✨ CDK methods added)
│   └── setup.py                 (✨ CDK deps added)
│
├── Documentation
│   ├── README.md                (✨ CDK section added)
│   ├── AWS_CDK_GUIDE.md         (✨ NEW - 7.9K)
│   ├── CDK_QUICK_REFERENCE.md   (✨ NEW - 4.1K)
│   ├── CHANGELOG_CDK.md         (✨ NEW - 4.9K)
│   ├── AWS_CDK_SUMMARY.md       (✨ NEW - 6.1K)
│   └── CDK_ARCHITECTURE.md      (✨ NEW - this file)
│
├── Examples
│   ├── example.py               (existing Pulumi)
│   ├── example_cdk.py           (✨ NEW - 2.0K)
│   ├── cdk_example_full.py      (✨ NEW - 3.0K)
│   └── example_comparison.py    (✨ NEW)
│
└── Tests
    ├── test_cdk.py              (✨ NEW)
    └── test_cdk_simple.py       (✨ NEW - 4.1K)
```

## Data Flow

```
┌──────────────┐
│ User defines │
│ components   │
└──────┬───────┘
       │
       ▼
┌──────────────┐     ┌─────────────────┐
│  IacFactory  │────→│ Component List  │
│              │     │ Connection List │
└──────┬───────┘     └─────────────────┘
       │
       ├─────────────────┬─────────────────┬──────────────────┐
       ▼                 ▼                 ▼                  ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│   Pulumi    │   │  AWS CDK    │   │   Mermaid   │   │   Future    │
│   Python    │   │   Python    │   │   Diagram   │   │   Formats   │
│   Code      │   │   Code      │   │   (C4)      │   │   (...)     │
└─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘
       │                 │                 │
       ▼                 ▼                 ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│ pulumi up   │   │ cdk deploy  │   │ View in     │
│             │   │             │   │ Markdown    │
└─────────────┘   └─────────────┘   └─────────────┘
```

## CDK Stack Generation Logic

```python
def generate_cdk_code(self) -> str:
    """
    1. Initialize output lines list
    2. Add docstring and imports
    3. Create Stack class definition
    4. Add __init__ method signature
    5. Call super().__init__()
    6. For each component:
       a. Get component type and technology
       b. Map to appropriate CDK construct
       c. Generate construct initialization
       d. Add to stack as self.{alias}
    7. Add connection comments
    8. Return joined lines
    """
```

## Component Type Detection

```
Component Type Check:
│
├─ if comp_type == "Gateway"
│  └─→ apigw.RestApi(...)
│
├─ elif comp_type == "Lambda Function"
│  └─→ lambda_.Function(...)
│
├─ elif comp_type == "Container"
│  └─→ ecs.FargateTaskDefinition(...)
│
├─ elif comp_type == "Database"
│  ├─ if "postgres" in technology
│  │  └─→ rds.DatabaseInstance(engine=POSTGRES)
│  └─ elif "mysql" in technology
│     └─→ rds.DatabaseInstance(engine=MYSQL)
│
├─ elif comp_type == "Cache"
│  └─→ elasticache.CfnCacheCluster(...)
│
└─ elif comp_type == "Archive Storage"
   └─→ s3.Bucket(...)
```

## Integration Points

```
┌─────────────────────────────────────────────────────┐
│              External Integrations                   │
├─────────────────────────────────────────────────────┤
│                                                      │
│  AWS CDK CLI                                        │
│  ├─ cdk init                                        │
│  ├─ cdk synth                                       │
│  ├─ cdk deploy                                      │
│  └─ cdk destroy                                     │
│                                                      │
│  AWS CloudFormation                                 │
│  ├─ Stack creation                                  │
│  ├─ Resource management                             │
│  └─ Change sets                                     │
│                                                      │
│  Python Package Ecosystem                           │
│  ├─ aws-cdk-lib                                     │
│  ├─ constructs                                      │
│  └─ boto3 (optional)                                │
│                                                      │
└─────────────────────────────────────────────────────┘
```

## Deployment Architecture

```
Developer Machine                AWS Cloud
─────────────────────────────────────────────────────
                                 
┌──────────────┐                ┌──────────────┐
│ iac-factory  │                │ CloudFormation│
│ generates    │───────────────→│ Stack        │
│ CDK code     │   cdk deploy   │              │
└──────────────┘                └──────┬───────┘
                                       │
                                       │ Creates
                                       │
                    ┌──────────────────┼──────────────────┐
                    ▼                  ▼                  ▼
              ┌──────────┐       ┌──────────┐      ┌──────────┐
              │ API      │       │ Lambda   │      │ RDS      │
              │ Gateway  │       │ Function │      │ Database │
              └──────────┘       └──────────┘      └──────────┘
```

## Benefits Architecture

```
┌─────────────────────────────────────────────────────┐
│              Single Source of Truth                  │
│         (iac-factory component definitions)          │
└────────────────────┬────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   Pulumi     │ │   AWS CDK    │ │   Diagrams   │
│              │ │              │ │              │
│ Multi-cloud  │ │ AWS-native   │ │ Visual docs  │
│ Flexibility  │ │ Deep AWS     │ │ Architecture │
│              │ │ integration  │ │ communication│
└──────────────┘ └──────────────┘ └──────────────┘
```

## Summary

The AWS CDK support architecture seamlessly integrates with the existing iac-factory design, providing an additional output format without disrupting existing functionality. The implementation follows CDK best practices and generates production-ready infrastructure code.

**Key Architectural Principles:**
- ✅ Single source of truth (component definitions)
- ✅ Multiple output formats (Pulumi, CDK, Mermaid)
- ✅ Clean separation of concerns
- ✅ Extensible design for future formats
- ✅ Type-safe code generation
- ✅ AWS best practices compliance
