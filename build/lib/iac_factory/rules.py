"""
Rules and validation system for iac-factory.

This module provides validation rules for components, connections, and
overall infrastructure architecture.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Set
from enum import Enum


class ValidationLevel(Enum):
    """Validation message severity levels."""
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"


class ValidationMessage:
    """A validation message with level, message, and location."""
    
    def __init__(self, level: ValidationLevel, message: str, location: str = ""):
        self.level = level
        self.message = message
        self.location = location
    
    def __repr__(self) -> str:
        loc = f" at {self.location}" if self.location else ""
        return f"{self.level.value}: {self.message}{loc}"


class ValidationReport:
    """Report containing all validation messages."""
    
    def __init__(self):
        self.messages: List[ValidationMessage] = []
    
    def add_error(self, message: str, location: str = ""):
        """Add an error message."""
        self.messages.append(ValidationMessage(ValidationLevel.ERROR, message, location))
    
    def add_warning(self, message: str, location: str = ""):
        """Add a warning message."""
        self.messages.append(ValidationMessage(ValidationLevel.WARNING, message, location))
    
    def add_info(self, message: str, location: str = ""):
        """Add an info message."""
        self.messages.append(ValidationMessage(ValidationLevel.INFO, message, location))
    
    @property
    def errors(self) -> List[ValidationMessage]:
        """Get all error messages."""
        return [m for m in self.messages if m.level == ValidationLevel.ERROR]
    
    @property
    def warnings(self) -> List[ValidationMessage]:
        """Get all warning messages."""
        return [m for m in self.messages if m.level == ValidationLevel.WARNING]
    
    @property
    def info(self) -> List[ValidationMessage]:
        """Get all info messages."""
        return [m for m in self.messages if m.level == ValidationLevel.INFO]
    
    @property
    def has_errors(self) -> bool:
        """Check if report contains any errors."""
        return len(self.errors) > 0
    
    def __repr__(self) -> str:
        return f"ValidationReport(errors={len(self.errors)}, warnings={len(self.warnings)}, info={len(self.info)})"


class Rule(ABC):
    """Abstract base class for validation rules."""
    
    @abstractmethod
    def validate(self, target, report: ValidationReport) -> None:
        """
        Validate the target and add messages to the report.
        
        Args:
            target: The object to validate
            report: ValidationReport to add messages to
        """
        pass


class ComponentRule(Rule):
    """Base class for component validation rules."""
    
    def validate(self, target, report: ValidationReport) -> None:
        """
        Validate a component.
        
        Args:
            target: The component to validate
            report: ValidationReport to add messages to
        """
        self.validate_name(target, report)
        self.validate_domain(target, report)
    
    def validate_name(self, component, report: ValidationReport) -> None:
        """Validate component name."""
        name = component.name
        
        if not name or len(name.strip()) == 0:
            report.add_error("Component name cannot be empty", f"Component: {name}")
            return
        
        if len(name) > 100:
            report.add_error(
                f"Component name too long ({len(name)} chars, max 100)",
                f"Component: {name}"
            )
        
        # Check for valid characters
        import re
        if not re.match(r'^[a-zA-Z0-9\s\-_.]+$', name):
            report.add_warning(
                "Component name contains special characters",
                f"Component: {name}"
            )
    
    def validate_domain(self, component, report: ValidationReport) -> None:
        """Validate component domain type."""
        domain = component.domain_type
        valid_domains = ["Public", "Web", "Application", "Data"]
        
        if domain not in valid_domains:
            report.add_error(
                f"Invalid domain type '{domain}'. Must be one of: {', '.join(valid_domains)}",
                f"Component: {component.name}"
            )


class ConnectionRule(Rule):
    """Base class for connection validation rules."""
    
    def validate(self, target, report: ValidationReport) -> None:
        """
        Validate a connection.
        
        Args:
            target: The connection to validate
            report: ValidationReport to add messages to
        """
        self.validate_direction(target, report)
        self.validate_properties(target, report)
    
    # Valid connection patterns (source_domain -> dest_domain)
    VALID_PATTERNS = {
        ("Public", "Web"),
        ("Public", "Application"),
        ("Web", "Application"),
        ("Application", "Data"),
        ("Data", "Data"),
        ("Application", "Application"),
        ("Web", "Web"),
    }
    
    # Warning patterns (allowed but not recommended)
    WARNING_PATTERNS = {
        ("Data", "Application"),  # Reverse dependency
    }
    
    # Invalid patterns
    INVALID_PATTERNS = {
        ("Application", "Public"),
        ("Application", "Web"),
        ("Data", "Public"),
        ("Data", "Web"),
    }
    
    def validate_direction(self, connection, report: ValidationReport) -> None:
        """Validate connection direction follows architectural patterns."""
        source_domain = connection.source.domain_type
        dest_domain = connection.destination.domain_type
        pattern = (source_domain, dest_domain)
        
        if pattern in self.INVALID_PATTERNS:
            report.add_error(
                f"Invalid connection: {source_domain} → {dest_domain}. "
                f"Lower layers should not connect to higher layers.",
                f"Connection: {connection.source.name} → {connection.destination.name}"
            )
        elif pattern in self.WARNING_PATTERNS:
            report.add_warning(
                f"Unusual connection: {source_domain} → {dest_domain}. "
                f"Consider reversing the dependency.",
                f"Connection: {connection.source.name} → {connection.destination.name}"
            )
    
    def validate_properties(self, connection, report: ValidationReport) -> None:
        """Validate connection properties."""
        if not connection.label or len(connection.label.strip()) == 0:
            report.add_warning(
                "Connection missing descriptive label",
                f"Connection: {connection.source.name} → {connection.destination.name}"
            )
        
        if not connection.technology or len(connection.technology.strip()) == 0:
            report.add_info(
                "Connection missing technology specification",
                f"Connection: {connection.source.name} → {connection.destination.name}"
            )


class ArchitectureRule(Rule):
    """Rules for overall architecture validation."""
    
    def validate(self, target, report: ValidationReport) -> None:
        """
        Validate architecture (factory).
        
        Args:
            target: The factory to validate
            report: ValidationReport to add messages to
        """
        self.validate_scale(target, report)
        self.validate_component_connections(target, report)
        self.detect_circular_dependencies(target, report)
    
    MAX_COMPONENTS = 50
    MAX_CONNECTIONS = 100
    MAX_COMPONENT_CONNECTIONS = 10
    WARN_COMPONENTS = 30
    WARN_CONNECTIONS = 50
    WARN_COMPONENT_CONNECTIONS = 5
    
    def validate_scale(self, factory, report: ValidationReport) -> None:
        """Validate factory scale limits."""
        num_components = len(factory.components)
        num_connections = len(factory.connections)
        
        if num_components > self.MAX_COMPONENTS:
            report.add_error(
                f"Too many components ({num_components}, max {self.MAX_COMPONENTS}). "
                f"Consider splitting into multiple factories.",
                "Factory"
            )
        elif num_components > self.WARN_COMPONENTS:
            report.add_warning(
                f"Large number of components ({num_components}). "
                f"Consider organizing into sub-systems.",
                "Factory"
            )
        
        if num_connections > self.MAX_CONNECTIONS:
            report.add_error(
                f"Too many connections ({num_connections}, max {self.MAX_CONNECTIONS}). "
                f"Consider simplifying architecture.",
                "Factory"
            )
        elif num_connections > self.WARN_CONNECTIONS:
            report.add_warning(
                f"Large number of connections ({num_connections}). "
                f"Architecture may be complex.",
                "Factory"
            )
    
    def validate_component_connections(self, factory, report: ValidationReport) -> None:
        """Validate connections per component."""
        from collections import defaultdict
        
        connection_count = defaultdict(int)
        
        for conn in factory.connections:
            connection_count[conn.source.name] += 1
            connection_count[conn.destination.name] += 1
        
        for component_name, count in connection_count.items():
            if count > self.MAX_COMPONENT_CONNECTIONS:
                report.add_error(
                    f"Component has too many connections ({count}, max {self.MAX_COMPONENT_CONNECTIONS})",
                    f"Component: {component_name}"
                )
            elif count > self.WARN_COMPONENT_CONNECTIONS:
                report.add_warning(
                    f"Component has many connections ({count}). Consider refactoring.",
                    f"Component: {component_name}"
                )
    
    def detect_circular_dependencies(self, factory, report: ValidationReport) -> None:
        """Detect circular dependencies in connections."""
        from collections import defaultdict, deque
        
        # Build adjacency list
        graph = defaultdict(list)
        for conn in factory.connections:
            graph[conn.source.name].append(conn.destination.name)
        
        # Check for cycles using DFS
        visited = set()
        rec_stack = set()
        
        def has_cycle(node, path):
            visited.add(node)
            rec_stack.add(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    if has_cycle(neighbor, path + [neighbor]):
                        return True
                elif neighbor in rec_stack:
                    cycle = path[path.index(neighbor):] + [neighbor]
                    report.add_warning(
                        f"Circular dependency detected: {' → '.join(cycle)}",
                        "Architecture"
                    )
                    return True
            
            rec_stack.remove(node)
            return False
        
        for component in factory.components:
            if component.name not in visited:
                has_cycle(component.name, [component.name])


class Validator:
    """Main validator that applies all rules."""
    
    def __init__(self):
        self.component_rules: List[ComponentRule] = [ComponentRule()]
        self.connection_rules: List[ConnectionRule] = [ConnectionRule()]
        self.architecture_rules: List[ArchitectureRule] = [ArchitectureRule()]
    
    def validate_factory(self, factory) -> ValidationReport:
        """
        Validate an entire factory.
        
        Args:
            factory: IacFactory instance to validate
            
        Returns:
            ValidationReport with all validation messages
        """
        report = ValidationReport()
        
        # Validate components
        for component in factory.components:
            for rule in self.component_rules:
                rule.validate_name(component, report)
                rule.validate_domain(component, report)
        
        # Check for duplicate names
        names = [c.name for c in factory.components]
        duplicates = set([n for n in names if names.count(n) > 1])
        for dup in duplicates:
            report.add_error(
                f"Duplicate component name: '{dup}'",
                "Factory"
            )
        
        # Validate connections
        for connection in factory.connections:
            for rule in self.connection_rules:
                rule.validate_direction(connection, report)
                rule.validate_properties(connection, report)
        
        # Validate architecture
        for rule in self.architecture_rules:
            rule.validate_scale(factory, report)
            rule.validate_component_connections(factory, report)
            rule.detect_circular_dependencies(factory, report)
        
        return report
    
    def add_component_rule(self, rule: ComponentRule):
        """Add a custom component rule."""
        self.component_rules.append(rule)
    
    def add_connection_rule(self, rule: ConnectionRule):
        """Add a custom connection rule."""
        self.connection_rules.append(rule)
    
    def add_architecture_rule(self, rule: ArchitectureRule):
        """Add a custom architecture rule."""
        self.architecture_rules.append(rule)


class ValidationError(Exception):
    """Exception raised when validation fails in strict mode."""
    
    def __init__(self, report: ValidationReport):
        self.report = report
        message = f"Validation failed with {len(report.errors)} error(s)"
        super().__init__(message)
