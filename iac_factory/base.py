"""
Base classes for iac-factory components.
"""
from abc import ABC, abstractmethod
from typing import Optional


class IacBase(ABC):
    """
    Abstract base class for all IaC components.
    
    All infrastructure components inherit from this class and must provide
    a name and domain type.
    """
    
    def __init__(self, name: str, domain_type: str = "Application"):
        """
        Initialize an IaC component.
        
        Args:
            name: Unique name for the component
            domain_type: Domain classification (Public, Web, Application, Data)
        """
        if domain_type not in ["Public", "Web", "Application", "Data"]:
            raise ValueError(
                f"Invalid domain_type '{domain_type}'. "
                "Must be one of: Public, Web, Application, Data"
            )
        
        self._name = name
        self._domain_type = domain_type
    
    @property
    def name(self) -> str:
        """Get the component name."""
        return self._name
    
    @property
    def domain_type(self) -> str:
        """Get the component domain type."""
        return self._domain_type
    
    @abstractmethod
    def get_component_type(self) -> str:
        """
        Get the component type identifier for Mermaid diagrams.
        
        Returns:
            String identifier for the component type
        """
        pass
    
    @abstractmethod
    def get_technology(self) -> str:
        """
        Get the technology description for this component.
        
        Returns:
            Technology description string
        """
        pass
    
    def get_description(self) -> str:
        """
        Get the description for this component.
        
        Returns:
            Description string
        """
        return f"{self.get_component_type()} in {self.domain_type} domain"
    
    def to_mermaid_alias(self) -> str:
        """
        Convert the component name to a valid Mermaid alias.
        
        Returns:
            Sanitized alias string
        """
        return self._name.replace("-", "_").replace(" ", "_").replace(".", "_")
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}', domain_type='{self.domain_type}')"
