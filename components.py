"""
Infrastructure component classes for iac-factory.
"""
from abc import abstractmethod
from typing import Optional
from .base import IacBase


class Gateway(IacBase):
    """
    Represents an API Gateway or Load Balancer component.
    """
    
    def __init__(self, name: str, domain_type: str = "Public", technology: str = "API Gateway"):
        """
        Initialize a Gateway component.
        
        Args:
            name: Unique name for the gateway
            domain_type: Domain classification (default: Public)
            technology: Technology used (e.g., "AWS API Gateway", "NGINX")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Gateway"
    
    def get_technology(self) -> str:
        return self._technology


class Process(IacBase):
    """
    Abstract base class for compute processes.
    """
    
    @abstractmethod
    def get_component_type(self) -> str:
        pass
    
    @abstractmethod
    def get_technology(self) -> str:
        pass


class Container(Process):
    """
    Represents a containerized application component.
    """
    
    def __init__(self, name: str, domain_type: str = "Application", technology: str = "Docker"):
        """
        Initialize a Container component.
        
        Args:
            name: Unique name for the container
            domain_type: Domain classification (default: Application)
            technology: Technology used (e.g., "Docker", "Kubernetes Pod")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Container"
    
    def get_technology(self) -> str:
        return self._technology


class Lambda(Process):
    """
    Represents a serverless function component.
    """
    
    def __init__(self, name: str, domain_type: str = "Application", technology: str = "Lambda"):
        """
        Initialize a Lambda component.
        
        Args:
            name: Unique name for the lambda function
            domain_type: Domain classification (default: Application)
            technology: Technology used (e.g., "AWS Lambda", "Azure Functions")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Lambda Function"
    
    def get_technology(self) -> str:
        return self._technology


class Store(IacBase):
    """
    Abstract base class for data storage components.
    """
    
    @abstractmethod
    def get_component_type(self) -> str:
        pass
    
    @abstractmethod
    def get_technology(self) -> str:
        pass


class Cache(Store):
    """
    Represents an in-memory cache component.
    """
    
    def __init__(self, name: str, domain_type: str = "Data", technology: str = "Redis"):
        """
        Initialize a Cache component.
        
        Args:
            name: Unique name for the cache
            domain_type: Domain classification (default: Data)
            technology: Technology used (e.g., "Redis", "Memcached")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Cache"
    
    def get_technology(self) -> str:
        return self._technology


class Rdms(Store):
    """
    Represents a relational database management system component.
    """
    
    def __init__(self, name: str, domain_type: str = "Data", technology: str = "PostgreSQL"):
        """
        Initialize an RDMS component.
        
        Args:
            name: Unique name for the database
            domain_type: Domain classification (default: Data)
            technology: Technology used (e.g., "PostgreSQL", "MySQL")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Database"
    
    def get_technology(self) -> str:
        return self._technology


class Archive(Store):
    """
    Represents an archival storage component.
    """
    
    def __init__(self, name: str, domain_type: str = "Data", technology: str = "S3 Glacier"):
        """
        Initialize an Archive component.
        
        Args:
            name: Unique name for the archive
            domain_type: Domain classification (default: Data)
            technology: Technology used (e.g., "S3 Glacier", "Azure Archive")
        """
        super().__init__(name, domain_type)
        self._technology = technology
    
    def get_component_type(self) -> str:
        return "Archive Storage"
    
    def get_technology(self) -> str:
        return self._technology
