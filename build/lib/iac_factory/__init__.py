"""
iac-factory: Define cloud infrastructure once, export to multiple IaC tools.

This package provides a component-based approach to infrastructure definition,
with code generation for multiple IaC tools (Pulumi, AWS CDK) and automatic
C4 architecture diagram generation using Mermaid.
"""

__version__ = "0.1.0"

from .base import IacBase
from .components import (
    Gateway,
    Process,
    Container,
    Lambda,
    Store,
    Cache,
    Rdms,
    Archive,
)
from .connection import Connection
from .factory import IacFactory
from .rules import (
    ValidationReport,
    ValidationError,
    ValidationLevel,
    ComponentRule,
    ConnectionRule,
    ArchitectureRule,
    Validator,
)

__all__ = [
    "IacBase",
    "Gateway",
    "Process",
    "Container",
    "Lambda",
    "Store",
    "Cache",
    "Rdms",
    "Archive",
    "Connection",
    "IacFactory",
    "ValidationReport",
    "ValidationError",
    "ValidationLevel",
    "ComponentRule",
    "ConnectionRule",
    "ArchitectureRule",
    "Validator",
]
