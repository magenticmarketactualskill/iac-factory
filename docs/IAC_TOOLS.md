# IaC Tool Integration Guide

This guide explains how to use iac-factory with different Infrastructure as Code tools.

## Philosophy

iac-factory follows a "define once, deploy anywhere" approach. You define your infrastructure using high-level components, then generate tool-specific code for deployment.

## Supported Tools

### Pulumi

Generate Pulumi Python code:

```python
factory.save_pulumi_code("__main__.py")
```

Deploy with:
```bash
pulumi up
```

### AWS CDK

Generate AWS CDK Python code:

```python
factory.save_cdk_code("stack.py")
```

Deploy with:
```bash
cdk deploy
```

## Component Mapping

| iac-factory Component | Pulumi | AWS CDK |
|----------------------|--------|---------|
| Gateway | ComponentResource | aws_apigateway.RestApi |
| Lambda | ComponentResource | aws_lambda.Function |
| Container | ComponentResource | aws_ecs.FargateTaskDefinition |
| Rdms (Database) | ComponentResource | aws_rds.DatabaseInstance |
| Cache | ComponentResource | aws_elasticache.CfnCacheCluster |
| Archive | ComponentResource | aws_s3.Bucket |

## Installation

### Pulumi
```bash
pip install pulumi pulumi-aws
```

### AWS CDK
```bash
pip install aws-cdk-lib constructs
```

## Deployment Workflows

### Pulumi Workflow

1. Generate code: `factory.save_pulumi_code("__main__.py")`
2. Initialize: `pulumi new python` (first time only)
3. Deploy: `pulumi up`
4. Destroy: `pulumi destroy`

### AWS CDK Workflow

1. Generate code: `factory.save_cdk_code("stack.py")`
2. Initialize: `cdk init app --language python` (first time only)
3. Bootstrap: `cdk bootstrap` (first time only)
4. Deploy: `cdk deploy`
5. Destroy: `cdk destroy`

## Advanced Configuration

### VPC Setup (AWS CDK)

Some resources require VPC configuration:

```python
from aws_cdk import aws_ec2 as ec2

# In your stack __init__:
vpc = ec2.Vpc(self, "MyVPC", max_azs=2)

# Use with RDS, ElastiCache, ECS
self.database = rds.DatabaseInstance(
    self, "Database",
    vpc=vpc,
    vpc_subnets=ec2.SubnetSelection(
        subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS
    )
)
```

### Lambda Configuration

Customize generated Lambda functions:

```python
# AWS CDK
self.function = lambda_.Function(
    self, "Handler",
    runtime=lambda_.Runtime.PYTHON_3_11,
    handler="index.handler",
    code=lambda_.Code.from_asset("lambda"),
    environment={"TABLE_NAME": "users"},
    timeout=Duration.seconds(30),
    memory_size=512
)
```

## Best Practices

1. **Version Control**: Commit both factory definitions and generated code
2. **Separate Environments**: Use different factory instances for dev/staging/prod
3. **Incremental Changes**: Regenerate code when architecture changes
4. **Review Generated Code**: Always review before deploying
5. **Customize After Generation**: Add tool-specific features as needed

## Migration Between Tools

To migrate from one IaC tool to another:

1. Keep your iac-factory component definitions
2. Generate code for the new tool
3. Review and customize the generated code
4. Deploy to a test environment
5. Validate functionality
6. Migrate production

## Troubleshooting

### Pulumi Issues

- **State conflicts**: Use `pulumi refresh` to sync state
- **Import errors**: Ensure `pulumi-aws` is installed
- **Stack not found**: Initialize with `pulumi stack init`

### AWS CDK Issues

- **Bootstrap required**: Run `cdk bootstrap` once per account/region
- **VPC errors**: Add VPC configuration for RDS, ElastiCache, ECS
- **Import errors**: Install `aws-cdk-lib` and `constructs`

## Resources

- [Pulumi Documentation](https://www.pulumi.com/docs/)
- [AWS CDK Documentation](https://docs.aws.amazon.com/cdk/)
- [iac-factory Examples](../examples/)
