"""
iac-factory: A Python package for generating IaC components and Mermaid diagrams.

This package provides a simplified interface for creating infrastructure as code
using Pulumi or AWS CDK and generating corresponding C4 architecture diagrams using Mermaid.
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
]
