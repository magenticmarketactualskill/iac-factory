"""
Connection class for defining relationships between IaC components.
"""
from typing import Optional
from .base import IacBase


class Connection:
    """
    Represents a connection between two IaC components.
    """
    
    def __init__(
        self,
        source: IacBase,
        destination: IacBase,
        label: str = "",
        technology: str = ""
    ):
        """
        Initialize a connection between two components.
        
        Args:
            source: The source component
            destination: The destination component
            label: Description of the connection (e.g., "Makes API calls")
            technology: Technology used for the connection (e.g., "HTTPS", "gRPC")
        """
        self._source = source
        self._destination = destination
        self._label = label or f"{source.name} to {destination.name}"
        self._technology = technology
    
    @property
    def source(self) -> IacBase:
        """Get the source component."""
        return self._source
    
    @property
    def destination(self) -> IacBase:
        """Get the destination component."""
        return self._destination
    
    @property
    def label(self) -> str:
        """Get the connection label."""
        return self._label
    
    @property
    def technology(self) -> str:
        """Get the connection technology."""
        return self._technology
    
    def to_mermaid_rel(self) -> str:
        """
        Convert the connection to a Mermaid relationship statement.
        
        Returns:
            Mermaid Rel() statement
        """
        source_alias = self._source.to_mermaid_alias()
        dest_alias = self._destination.to_mermaid_alias()
        
        if self._technology:
            return f'  Rel({source_alias}, {dest_alias}, "{self._label}", "{self._technology}")'
        else:
            return f'  Rel({source_alias}, {dest_alias}, "{self._label}")'
    
    def __repr__(self) -> str:
        return (
            f"Connection(source={self._source.name}, "
            f"destination={self._destination.name}, "
            f"label='{self._label}')"
        )
