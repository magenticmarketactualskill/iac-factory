"""
IacFactory class for orchestrating infrastructure components and generating outputs.
"""
from typing import List, Dict, Optional
from collections import defaultdict
from .base import IacBase
from .connection import Connection
from .rules import Validator, ValidationReport, ValidationError


class IacFactory:
    """
    Factory class for managing IaC components and generating Pulumi code and Mermaid diagrams.
    """
    
    def __init__(self, name: str = "Infrastructure", strict: bool = False):
        """
        Initialize the IacFactory.
        
        Args:
            name: Name of the infrastructure project
            strict: If True, validation errors prevent code generation
        """
        self._name = name
        self._components: List[IacBase] = []
        self._connections: List[Connection] = []
        self._strict = strict
        self._validator = Validator()
    
    @property
    def name(self) -> str:
        """Get the factory name."""
        return self._name
    
    @property
    def components(self) -> List[IacBase]:
        """Get all components."""
        return self._components.copy()
    
    @property
    def connections(self) -> List[Connection]:
        """Get all connections."""
        return self._connections.copy()
    
    def add_component(self, component: IacBase) -> None:
        """
        Add a component to the factory.
        
        Args:
            component: The IaC component to add
        """
        # Check for duplicate names
        if any(c.name == component.name for c in self._components):
            raise ValueError(f"Component with name '{component.name}' already exists")
        
        self._components.append(component)
    
    def add_connection(
        self,
        source: IacBase,
        destination: IacBase,
        label: str = "",
        technology: str = ""
    ) -> None:
        """
        Add a connection between two components.
        
        Args:
            source: The source component
            destination: The destination component
            label: Description of the connection
            technology: Technology used for the connection
        """
        # Verify both components exist in the factory
        if source not in self._components:
            raise ValueError(f"Source component '{source.name}' not found in factory")
        if destination not in self._components:
            raise ValueError(f"Destination component '{destination.name}' not found in factory")
        
        connection = Connection(source, destination, label, technology)
        self._connections.append(connection)
    
    def generate_mermaid_diagram(self) -> str:
        """
        Generate a Mermaid C4 Container diagram from the components and connections.
        
        Returns:
            Mermaid diagram syntax as a string
        """
        lines = []
        lines.append("C4Container")
        lines.append(f'  title Container diagram for {self._name}')
        lines.append("")
        
        # Group components by domain type
        domain_groups: Dict[str, List[IacBase]] = defaultdict(list)
        for component in self._components:
            domain_groups[component.domain_type].append(component)
        
        # Generate boundaries and components
        for domain_type, components in sorted(domain_groups.items()):
            if len(components) > 0:
                boundary_alias = f"boundary_{domain_type.lower()}"
                lines.append(f'  Boundary({boundary_alias}, "{domain_type} Domain") {{')
                
                for component in components:
                    alias = component.to_mermaid_alias()
                    name = component.name
                    tech = component.get_technology()
                    desc = component.get_description()
                    
                    # Determine the Mermaid element type
                    comp_type = component.get_component_type()
                    if "Database" in comp_type or "Cache" in comp_type:
                        element_type = "ContainerDb"
                    elif "Archive" in comp_type:
                        element_type = "ContainerQueue"
                    else:
                        element_type = "Container"
                    
                    lines.append(f'    {element_type}({alias}, "{name}", "{tech}", "{desc}")')
                
                lines.append("  }")
                lines.append("")
        
        # Generate relationships
        if self._connections:
            for connection in self._connections:
                lines.append(connection.to_mermaid_rel())
        
        return "\n".join(lines)
    
    def generate_pulumi_code(self) -> str:
        """
        Generate Python code for Pulumi components.
        
        Returns:
            Python code as a string
        """
        lines = []
        lines.append('"""')
        lines.append(f'Pulumi infrastructure code for {self._name}')
        lines.append('Generated by iac-factory')
        lines.append('"""')
        lines.append("import pulumi")
        lines.append("import pulumi_aws as aws")
        lines.append("")
        lines.append("# Components")
        
        for component in self._components:
            alias = component.to_mermaid_alias()
            comp_type = component.get_component_type()
            
            lines.append(f"# {comp_type}: {component.name}")
            lines.append(f'# Domain: {component.domain_type}')
            lines.append(f'# Technology: {component.get_technology()}')
            lines.append(f"{alias} = pulumi.ComponentResource(")
            lines.append(f'    "{comp_type}",')
            lines.append(f'    "{component.name}",')
            lines.append(f'    None,')
            lines.append(f'    pulumi.ResourceOptions()')
            lines.append(")")
            lines.append("")
        
        # Add connection comments
        if self._connections:
            lines.append("# Connections")
            for connection in self._connections:
                lines.append(
                    f"# {connection.source.name} -> {connection.destination.name}: "
                    f"{connection.label}"
                )
        
        return "\n".join(lines)
    
    def generate_cdk_code(self) -> str:
        """
        Generate Python code for AWS CDK components.
        
        Returns:
            Python code as a string
        """
        lines = []
        lines.append('"""')
        lines.append(f'AWS CDK infrastructure code for {self._name}')
        lines.append('Generated by iac-factory')
        lines.append('"""')
        lines.append("from aws_cdk import (")
        lines.append("    Stack,")
        lines.append("    aws_apigateway as apigw,")
        lines.append("    aws_lambda as lambda_,")
        lines.append("    aws_ec2 as ec2,")
        lines.append("    aws_ecs as ecs,")
        lines.append("    aws_rds as rds,")
        lines.append("    aws_elasticache as elasticache,")
        lines.append("    aws_s3 as s3,")
        lines.append(")")
        lines.append("from constructs import Construct")
        lines.append("")
        lines.append("")
        lines.append(f"class {self._name.replace(' ', '').replace('-', '')}Stack(Stack):")
        lines.append('    """')
        lines.append(f'    CDK Stack for {self._name}')
        lines.append('    """')
        lines.append("")
        lines.append("    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:")
        lines.append("        super().__init__(scope, construct_id, **kwargs)")
        lines.append("")
        lines.append("        # Components")
        
        for component in self._components:
            alias = component.to_mermaid_alias()
            comp_type = component.get_component_type()
            tech = component.get_technology().lower()
            
            lines.append(f"        # {comp_type}: {component.name}")
            lines.append(f'        # Domain: {component.domain_type}')
            lines.append(f'        # Technology: {component.get_technology()}')
            
            # Generate appropriate CDK construct based on component type
            if comp_type == "Gateway":
                lines.append(f"        self.{alias} = apigw.RestApi(")
                lines.append(f'            self, "{alias}",')
                lines.append(f'            rest_api_name="{component.name}",')
                lines.append(f'            description="{component.get_description()}"')
                lines.append("        )")
            
            elif comp_type == "Lambda Function":
                lines.append(f"        self.{alias} = lambda_.Function(")
                lines.append(f'            self, "{alias}",')
                lines.append(f'            function_name="{component.name}",')
                lines.append(f'            runtime=lambda_.Runtime.PYTHON_3_11,')
                lines.append(f'            handler="index.handler",')
                lines.append(f'            code=lambda_.Code.from_asset("lambda"),')
                lines.append(f'            description="{component.get_description()}"')
                lines.append("        )")
            
            elif comp_type == "Container":
                lines.append(f"        # Container requires VPC and ECS cluster setup")
                lines.append(f"        # self.{alias} = ecs.FargateTaskDefinition(...)")
            
            elif comp_type == "Database":
                if "postgres" in tech or "mysql" in tech:
                    engine = "POSTGRES" if "postgres" in tech else "MYSQL"
                    lines.append(f"        self.{alias} = rds.DatabaseInstance(")
                    lines.append(f'            self, "{alias}",')
                    lines.append(f'            database_name="{alias}",')
                    lines.append(f'            engine=rds.DatabaseInstanceEngine.{engine},')
                    lines.append(f'            # vpc=vpc,  # Requires VPC setup')
                    lines.append(f'            # vpc_subnets=...,')
                    lines.append("        )")
                else:
                    lines.append(f"        # self.{alias} = rds.DatabaseInstance(...)")
            
            elif comp_type == "Cache":
                lines.append(f"        self.{alias} = elasticache.CfnCacheCluster(")
                lines.append(f'            self, "{alias}",')
                lines.append(f'            cache_node_type="cache.t3.micro",')
                lines.append(f'            engine="redis",')
                lines.append(f'            num_cache_nodes=1,')
                lines.append("        )")
            
            elif comp_type == "Archive Storage":
                lines.append(f"        self.{alias} = s3.Bucket(")
                lines.append(f'            self, "{alias}",')
                lines.append(f'            bucket_name="{alias.lower()}",')
                lines.append("        )")
            
            else:
                lines.append(f"        # self.{alias} = # TODO: Define CDK construct")
            
            lines.append("")
        
        # Add connection comments
        if self._connections:
            lines.append("        # Connections")
            for connection in self._connections:
                lines.append(
                    f"        # {connection.source.name} -> {connection.destination.name}: "
                    f"{connection.label}"
                )
        
        return "\n".join(lines)
    
    def save_mermaid_diagram(self, filepath: str) -> None:
        """
        Save the Mermaid diagram to a file.
        
        Args:
            filepath: Path to save the diagram
        """
        with open(filepath, 'w') as f:
            f.write("```mermaid\n")
            f.write(self.generate_mermaid_diagram())
            f.write("\n```\n")
    
    def save_pulumi_code(self, filepath: str) -> None:
        """
        Save the Pulumi code to a file.
        
        Args:
            filepath: Path to save the code
        """
        with open(filepath, 'w') as f:
            f.write(self.generate_pulumi_code())
    
    def save_cdk_code(self, filepath: str) -> None:
        """
        Save the AWS CDK code to a file.
        
        Args:
            filepath: Path to save the code
        """
        with open(filepath, 'w') as f:
            f.write(self.generate_cdk_code())
    
    def validate(self, raise_on_error: bool = None) -> ValidationReport:
        """
        Validate the factory configuration.
        
        Args:
            raise_on_error: If True, raise ValidationError on errors.
                          If None, uses factory's strict setting.
        
        Returns:
            ValidationReport with all validation messages
            
        Raises:
            ValidationError: If validation fails and raise_on_error is True
        """
        report = self._validator.validate_factory(self)
        
        should_raise = raise_on_error if raise_on_error is not None else self._strict
        
        if should_raise and report.has_errors:
            raise ValidationError(report)
        
        return report
    
    def get_validation_report(self) -> ValidationReport:
        """
        Get a validation report without raising exceptions.
        
        Returns:
            ValidationReport with all validation messages
        """
        return self._validator.validate_factory(self)
    
    def add_rule(self, rule):
        """
        Add a custom validation rule.
        
        Args:
            rule: ComponentRule, ConnectionRule, or ArchitectureRule instance
        """
        from .rules import ComponentRule, ConnectionRule, ArchitectureRule
        
        if isinstance(rule, ComponentRule):
            self._validator.add_component_rule(rule)
        elif isinstance(rule, ConnectionRule):
            self._validator.add_connection_rule(rule)
        elif isinstance(rule, ArchitectureRule):
            self._validator.add_architecture_rule(rule)
        else:
            raise TypeError(f"Invalid rule type: {type(rule)}")
    
    def __repr__(self) -> str:
        return (
            f"IacFactory(name='{self._name}', "
            f"components={len(self._components)}, "
            f"connections={len(self._connections)}, "
            f"strict={self._strict})"
        )
