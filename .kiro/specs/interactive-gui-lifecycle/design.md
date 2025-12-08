# Design Document: Interactive GUI for Infrastructure Lifecycle Management

## Overview

This design document outlines the architecture for adding an interactive graphical user interface (GUI) to the iac-factory package. The GUI will enable visual infrastructure design through drag-and-drop components, real-time deployment and monitoring, and complete lifecycle management from creation to destruction. The system will be built as a web-based application using modern frontend technologies while maintaining tight integration with the existing iac-factory Python backend.

The GUI architecture follows a client-server model where a Python backend (Flask/FastAPI) serves the web interface and handles IaC operations, while a Juris.js-based frontend provides the interactive canvas and user experience. Juris.js is a lightweight, declarative UI framework that enables building reactive interfaces with minimal overhead. This separation allows the GUI to be optional - users can continue using iac-factory programmatically while GUI users benefit from visual tooling.

## Architecture

### High-Level Architecture

The system consists of four major layers:

1. **Presentation Layer (Frontend)**: Juris.js-based web application with canvas rendering, component palette, and property editors
2. **API Layer (Backend)**: Python REST API that exposes iac-factory operations and manages deployment workflows
3. **Business Logic Layer**: Enhanced iac-factory core with state management, validation, and deployment orchestration
4. **Infrastructure Layer**: Integration with Pulumi/CDK CLIs and cloud provider APIs for deployment and monitoring

```mermaid
graph TB
    subgraph "Frontend (Juris.js)"
        A[Canvas Component]
        B[Component Palette]
        C[Properties Panel]
        D[Code Viewer]
        E[Monitoring Dashboard]
    end
    
    subgraph "Backend API (Flask/FastAPI)"
        F[REST Endpoints]
        G[WebSocket Handler]
        H[File Manager]
    end
    
    subgraph "Business Logic"
        I[IacFactory Enhanced]
        J[State Manager]
        K[Validator]
        L[Deployment Orchestrator]
    end
    
    subgraph "Infrastructure"
        M[Pulumi CLI]
        N[CDK CLI]
        O[Cloud Provider APIs]
    end
    
    A --> F
    B --> F
    C --> F
    D --> F
    E --> G
    
    F --> I
    F --> J
    F --> K
    G --> L
    H --> I
    
    L --> M
    L --> N
    L --> O
    M --> O
    N --> O
```

### Technology Stack

**Frontend:**
- Juris.js for declarative UI components and reactive state management
- SVG-based canvas for component and connection rendering
- Vanilla CSS or lightweight CSS framework for styling
- Fetch API for HTTP requests
- WebSocket API for real-time updates

**Backend:**
- FastAPI for REST API (chosen for async support and WebSocket capabilities)
- Pydantic for data validation
- Socket.IO for real-time communication
- asyncio for concurrent operations

**Deployment Integration:**
- Pulumi Automation API for programmatic Pulumi operations
- AWS CDK CLI wrapper for CDK deployments
- Boto3 for AWS resource monitoring
- Cloud provider SDKs for multi-cloud support

## Components and Interfaces

### Frontend Components

#### 1. Canvas Component
The main workspace where users design infrastructure visually.

**Responsibilities:**
- Render components as draggable nodes
- Handle drag-and-drop from palette
- Manage connection drawing between components
- Provide zoom and pan capabilities
- Highlight selected components
- Display component states (deployed, error, etc.)

**Key Methods:**
```javascript
// Juris.js component definition
const CanvasComponent = {
  state: {
    components: [],
    connections: [],
    selectedId: null
  },
  
  onComponentDrop(componentType, position) {
    // Add component to state
  },
  
  onComponentSelect(componentId) {
    // Update selected component
  },
  
  onConnectionStart(sourceId) {
    // Begin connection drawing
  },
  
  onConnectionEnd(targetId) {
    // Complete connection
  },
  
  updateComponentState(componentId, state) {
    // Update component deployment state
  },
  
  exportToJSON() {
    // Serialize design state
  },
  
  loadFromJSON(design) {
    // Deserialize and render design
  }
}
```

#### 2. Component Palette
Sidebar displaying available component types for drag-and-drop.

**Responsibilities:**
- Display all component types (Gateway, Container, Lambda, Cache, Rdms, Archive)
- Provide drag handles for each component type
- Show component icons and descriptions
- Group components by category

#### 3. Properties Panel
Side panel for editing selected component or connection properties.

**Responsibilities:**
- Display editable fields for component properties (name, domain_type, technology)
- Display editable fields for connection properties (label, technology)
- Validate input in real-time
- Apply changes to the underlying model
- Show validation errors

**Key Interface:**
```javascript
// Juris.js component definition
const PropertiesPanel = {
  state: {
    component: null,
    connection: null,
    validationErrors: []
  },
  
  onPropertyChange(property, value) {
    // Validate and update property
  }
}
```

#### 4. Code Viewer
Panel displaying generated IaC code and diagrams.

**Responsibilities:**
- Display Mermaid diagrams with syntax highlighting
- Display Pulumi code with syntax highlighting
- Display CDK code with syntax highlighting
- Provide copy-to-clipboard functionality
- Allow export to files

#### 5. Monitoring Dashboard
Real-time view of deployed infrastructure health and metrics.

**Responsibilities:**
- Display resource states (running, stopped, error)
- Show key metrics (CPU, memory, request count)
- Display logs for selected resources
- Provide refresh controls
- Alert on error states

### Backend API Endpoints

#### Design Management
```python
POST   /api/designs                    # Create new design
GET    /api/designs/{id}               # Load design
PUT    /api/designs/{id}               # Update design
DELETE /api/designs/{id}               # Delete design
GET    /api/designs                    # List all designs
```

#### Component Operations
```python
POST   /api/designs/{id}/components    # Add component
PUT    /api/designs/{id}/components/{cid}  # Update component
DELETE /api/designs/{id}/components/{cid}  # Delete component
```

#### Connection Operations
```python
POST   /api/designs/{id}/connections   # Add connection
PUT    /api/designs/{id}/connections/{cid}  # Update connection
DELETE /api/designs/{id}/connections/{cid}  # Delete connection
```

#### Code Generation
```python
POST   /api/designs/{id}/generate/mermaid  # Generate Mermaid diagram
POST   /api/designs/{id}/generate/pulumi   # Generate Pulumi code
POST   /api/designs/{id}/generate/cdk      # Generate CDK code
```

#### Deployment Operations
```python
POST   /api/designs/{id}/deploy        # Deploy infrastructure
POST   /api/designs/{id}/destroy       # Destroy infrastructure
GET    /api/designs/{id}/status        # Get deployment status
```

#### Monitoring
```python
GET    /api/designs/{id}/resources     # Get resource states
GET    /api/designs/{id}/resources/{rid}/metrics  # Get resource metrics
GET    /api/designs/{id}/resources/{rid}/logs     # Get resource logs
```

#### WebSocket Events
```python
# Real-time deployment progress
ws://api/designs/{id}/deploy/stream

# Real-time monitoring updates
ws://api/designs/{id}/monitor/stream
```

### Backend Core Classes

#### DesignManager
Manages design persistence and retrieval.

```python
class DesignManager:
    def create_design(self, name: str) -> Design:
        """Create a new infrastructure design."""
        
    def load_design(self, design_id: str) -> Design:
        """Load an existing design."""
        
    def save_design(self, design: Design) -> None:
        """Persist design to storage."""
        
    def delete_design(self, design_id: str) -> None:
        """Delete a design."""
        
    def list_designs(self) -> List[DesignSummary]:
        """List all available designs."""
```

#### DeploymentOrchestrator
Manages deployment and destruction workflows.

```python
class DeploymentOrchestrator:
    def deploy(self, design: Design, tool: str, progress_callback: Callable) -> DeploymentResult:
        """Deploy infrastructure using specified IaC tool."""
        
    def destroy(self, design: Design, progress_callback: Callable) -> DestructionResult:
        """Destroy deployed infrastructure."""
        
    def get_status(self, design_id: str) -> DeploymentStatus:
        """Get current deployment status."""
        
    async def stream_deployment_progress(self, design_id: str) -> AsyncIterator[ProgressEvent]:
        """Stream real-time deployment progress."""
```

#### ResourceMonitor
Monitors deployed infrastructure resources.

```python
class ResourceMonitor:
    def get_resource_states(self, design_id: str) -> List[ResourceState]:
        """Get current state of all deployed resources."""
        
    def get_resource_metrics(self, resource_id: str) -> ResourceMetrics:
        """Get metrics for a specific resource."""
        
    def get_resource_logs(self, resource_id: str, limit: int) -> List[LogEntry]:
        """Get recent logs for a resource."""
        
    async def stream_resource_updates(self, design_id: str) -> AsyncIterator[ResourceUpdate]:
        """Stream real-time resource state updates."""
```

#### EnhancedIacFactory
Extended version of IacFactory with state management.

```python
class EnhancedIacFactory(IacFactory):
    def __init__(self, name: str, design_id: str):
        super().__init__(name)
        self.design_id = design_id
        self.component_states: Dict[str, ComponentState] = {}
        
    def set_component_state(self, component_id: str, state: ComponentState) -> None:
        """Update the deployment state of a component."""
        
    def get_component_state(self, component_id: str) -> ComponentState:
        """Get the current state of a component."""
        
    def to_json(self) -> dict:
        """Serialize factory to JSON for persistence."""
        
    @classmethod
    def from_json(cls, data: dict) -> 'EnhancedIacFactory':
        """Deserialize factory from JSON."""
```

## Data Models

### Design
Represents a complete infrastructure design.

```python
@dataclass
class Design:
    id: str
    name: str
    created_at: datetime
    updated_at: datetime
    factory: EnhancedIacFactory
    deployment_status: DeploymentStatus
    metadata: Dict[str, Any]
```

### ComponentState
Tracks the deployment state of a component.

```python
class ComponentState(Enum):
    UNDEPLOYED = "undeployed"
    DEPLOYING = "deploying"
    DEPLOYED = "deployed"
    UPDATING = "updating"
    DESTROYING = "destroying"
    ERROR = "error"

@dataclass
class ComponentStateInfo:
    state: ComponentState
    resource_id: Optional[str]  # Cloud provider resource ID
    error_message: Optional[str]
    last_updated: datetime
```

### DeploymentStatus
Tracks overall deployment state.

```python
class DeploymentStatus(Enum):
    NOT_DEPLOYED = "not_deployed"
    DEPLOYING = "deploying"
    DEPLOYED = "deployed"
    DEPLOYMENT_FAILED = "deployment_failed"
    DESTROYING = "destroying"
    DESTRUCTION_FAILED = "destruction_failed"

@dataclass
class DeploymentInfo:
    status: DeploymentStatus
    tool: str  # "pulumi" or "cdk"
    stack_name: Optional[str]
    outputs: Dict[str, Any]
    error: Optional[str]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
```

### ResourceMetrics
Metrics for a deployed resource.

```python
@dataclass
class ResourceMetrics:
    resource_id: str
    timestamp: datetime
    metrics: Dict[str, float]  # e.g., {"cpu_utilization": 45.2, "memory_used": 1024}
```

### ProgressEvent
Real-time deployment progress event.

```python
@dataclass
class ProgressEvent:
    event_type: str  # "log", "state_change", "error", "complete"
    timestamp: datetime
    message: str
    component_id: Optional[str]
    data: Dict[str, Any]
```

## 
Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

Property 1: Component creation from drag-and-drop
*For any* component type and canvas position, dragging a component from the palette to the canvas should create a new component instance at that position with the correct type.
**Validates: Requirements 1.2**

Property 2: Component selection displays properties
*For any* component on the canvas, clicking it should display the properties panel with editable fields for name, domain_type, and technology.
**Validates: Requirements 1.3**

Property 3: Property modifications are validated and applied
*For any* component property modification, the system should validate the input and immediately update the component if valid, or display an error if invalid.
**Validates: Requirements 1.4**

Property 4: Design persistence round-trip
*For any* design state, saving and then loading should reconstruct an equivalent design with all components and connections preserved.
**Validates: Requirements 1.5, 7.1, 7.3**

Property 5: Connection creation between components
*For any* pair of components on the canvas, creating a connection from source to destination should result in a connection existing in both the canvas and the underlying model.
**Validates: Requirements 2.1**

Property 6: Connection selection displays properties
*For any* connection on the canvas, clicking it should display the properties panel with editable fields for label and technology.
**Validates: Requirements 2.2**

Property 7: Connection property updates are immediate
*For any* connection property modification, the system should immediately update the connection in both the canvas and the model.
**Validates: Requirements 2.3**

Property 8: Connection deletion removes from all representations
*For any* connection, deleting it should remove it from both the canvas display and the underlying model, with no references remaining.
**Validates: Requirements 2.4**

Property 9: Connections render with directional arrows
*For any* created connection, the canvas should render it with directional arrows indicating data flow from source to destination.
**Validates: Requirements 2.5**

Property 10: Mermaid generation produces valid output
*For any* canvas state with components and connections, generating Mermaid diagrams should produce syntactically valid Mermaid C4 code.
**Validates: Requirements 3.1**

Property 11: Pulumi generation produces valid output
*For any* canvas state with components and connections, generating Pulumi code should produce syntactically valid Python code using Pulumi APIs.
**Validates: Requirements 3.2**

Property 12: CDK generation produces valid output
*For any* canvas state with components and connections, generating CDK code should produce syntactically valid Python code using AWS CDK APIs.
**Validates: Requirements 3.3**

Property 13: Generated code is displayed
*For any* code generation operation, the generated code should appear in the code viewer panel upon completion.
**Validates: Requirements 3.4**

Property 14: Export creates files
*For any* design with generated code, exporting should create files in the specified directory with the correct content.
**Validates: Requirements 3.5**

Property 15: Deployment validates before proceeding
*For any* design, clicking deploy should trigger validation and only proceed if validation passes.
**Validates: Requirements 4.1**

Property 16: Valid designs can be deployed
*For any* valid design, deployment should execute using the selected IaC tool (Pulumi or CDK).
**Validates: Requirements 4.2**

Property 17: Deployment progress is displayed
*For any* deployment in progress, the system should display real-time progress updates and logs to the user.
**Validates: Requirements 4.3**

Property 18: Successful deployment updates component states
*For any* design, after successful deployment, all components should have their state updated to "deployed".
**Validates: Requirements 4.4**

Property 19: Failed deployment displays errors
*For any* deployment that fails, the system should display error messages and make logs available for review.
**Validates: Requirements 4.5**

Property 20: Deployed infrastructure state is retrieved
*For any* deployed design, the system should retrieve and display the current state of all resources.
**Validates: Requirements 5.1**

Property 21: Monitoring view refreshes periodically
*For any* active monitoring view, resource states should be refreshed at regular intervals (e.g., every 30 seconds).
**Validates: Requirements 5.2**

Property 22: State changes update visual indicators
*For any* resource state change, the canvas should update the visual indicators for the corresponding component.
**Validates: Requirements 5.3**

Property 23: Deployed component click shows metrics
*For any* deployed component, clicking it should display detailed metrics and logs for that resource.
**Validates: Requirements 5.4**

Property 24: Error states trigger visual alerts
*For any* resource that enters an error state, the corresponding component should be highlighted with a visual alert.
**Validates: Requirements 5.5**

Property 25: Destruction requires confirmation
*For any* component selection, clicking destroy should prompt for confirmation before proceeding.
**Validates: Requirements 6.1**

Property 26: Confirmed destruction executes
*For any* confirmed destruction request, the system should execute the destroy operation using the IaC tool.
**Validates: Requirements 6.2**

Property 27: Destruction progress is displayed
*For any* destruction in progress, the system should display real-time progress updates.
**Validates: Requirements 6.3**

Property 28: Successful destruction updates component states
*For any* design, after successful destruction, all components should have their state updated to "undeployed".
**Validates: Requirements 6.4**

Property 29: Failed destruction displays errors and preserves state
*For any* destruction that fails, the system should display error messages and preserve the current component states.
**Validates: Requirements 6.5**

Property 30: Invalid file formats are rejected
*For any* invalid JSON file, attempting to load it should display validation errors and not modify the current design.
**Validates: Requirements 7.4**

Property 31: Modifications set unsaved flag
*For any* design modification (adding/removing/editing components or connections), the system should indicate unsaved changes.
**Validates: Requirements 7.5**

Property 32: Domain type validation
*For any* component creation or modification, the system should validate that domain_type is one of the allowed values (Public, Web, Application, Data).
**Validates: Requirements 8.1**

Property 33: Connection validation checks component existence
*For any* connection creation, the system should validate that both source and destination components exist.
**Validates: Requirements 8.2**

Property 34: Validation errors are displayed
*For any* validation error, the system should display error messages near the affected components.
**Validates: Requirements 8.3**

Property 35: Invalid designs cannot be deployed
*For any* design with validation errors, the deploy button should be disabled and deployment should not proceed.
**Validates: Requirements 8.4**

Property 36: Error resolution enables deployment
*For any* design, when all validation errors are resolved, error indicators should be removed and deployment should be enabled.
**Validates: Requirements 8.5**

## Error Handling

### Frontend Error Handling

**Network Errors:**
- Display user-friendly error messages when API calls fail
- Implement retry logic with exponential backoff for transient failures
- Show connection status indicator in the UI
- Cache design state locally to prevent data loss

**Validation Errors:**
- Display inline validation errors near affected components
- Prevent invalid operations (e.g., deploying invalid designs)
- Provide clear guidance on how to fix errors
- Highlight invalid fields in red

**User Input Errors:**
- Validate all user inputs before sending to backend
- Provide immediate feedback on invalid inputs
- Use type-safe forms with proper constraints
- Prevent submission of invalid data

### Backend Error Handling

**IaC Tool Errors:**
- Capture stderr from Pulumi/CDK CLI executions
- Parse error messages to extract actionable information
- Return structured error responses to frontend
- Log full error details for debugging

**Cloud Provider Errors:**
- Handle API rate limiting with retry logic
- Catch and translate cloud provider error codes
- Provide meaningful error messages to users
- Implement circuit breakers for failing services

**State Management Errors:**
- Validate design state before operations
- Handle concurrent modification conflicts
- Implement atomic operations where possible
- Provide rollback capabilities for failed operations

**File System Errors:**
- Handle missing directories gracefully
- Validate file permissions before operations
- Provide clear error messages for I/O failures
- Implement proper cleanup on failures

### Error Recovery Strategies

**Deployment Failures:**
- Preserve pre-deployment state
- Provide option to retry deployment
- Allow partial rollback of failed deployments
- Display detailed error logs for troubleshooting

**Destruction Failures:**
- Mark resources that failed to destroy
- Provide manual cleanup instructions
- Allow retry of destruction for specific resources
- Warn about potential cost implications

**Data Loss Prevention:**
- Auto-save designs periodically
- Implement undo/redo functionality
- Warn before destructive operations
- Maintain backup of last known good state

## Testing Strategy

### Unit Testing

**Frontend Unit Tests:**
- Test individual Juris.js components in isolation
- Test state management logic
- Test utility functions for data transformation
- Test validation logic
- Use Jest or Vitest for testing
- Mock API calls and external dependencies

**Backend Unit Tests:**
- Test API endpoint handlers
- Test business logic in isolation
- Test data serialization/deserialization
- Test validation functions
- Use pytest with fixtures
- Mock external dependencies (Pulumi, CDK, cloud APIs)

### Property-Based Testing

The system will use Hypothesis (Python) for backend property-based tests and fast-check (JavaScript) for frontend property-based tests. Each property-based test will run a minimum of 100 iterations.

**Backend Property Tests:**
- Test design serialization/deserialization round-trips
- Test validation logic with random inputs
- Test state transitions with random sequences
- Test code generation with random designs

**Frontend Property Tests:**
- Test canvas operations with random component arrangements
- Test connection creation with random component pairs
- Test property editing with random valid/invalid inputs
- Test undo/redo with random operation sequences

### Integration Testing

**API Integration Tests:**
- Test complete API workflows (create design → add components → deploy)
- Test WebSocket communication for real-time updates
- Test file upload/download operations
- Test error handling across API boundaries

**IaC Tool Integration Tests:**
- Test Pulumi Automation API integration
- Test CDK CLI wrapper functionality
- Test deployment and destruction workflows
- Use test cloud accounts with cleanup

**End-to-End Tests:**
- Test complete user workflows from UI to deployment
- Test monitoring and destruction flows
- Use Playwright or Cypress for browser automation
- Run against test environments

### Performance Testing

**Frontend Performance:**
- Test canvas rendering with large numbers of components (100+)
- Test responsiveness of drag-and-drop operations
- Measure time to load and render complex designs
- Profile Juris.js component re-renders and state updates

**Backend Performance:**
- Test API response times under load
- Test concurrent deployment operations
- Measure code generation performance for large designs
- Profile database query performance

### Security Testing

**Input Validation:**
- Test with malicious inputs (SQL injection, XSS attempts)
- Test file upload restrictions
- Test API authentication and authorization
- Test rate limiting

**Deployment Security:**
- Test that deployments use proper credentials
- Test isolation between different user designs
- Test that sensitive data is not logged
- Test secure communication (HTTPS, WSS)

## Implementation Notes

### Phase 1: Core GUI (Weeks 1-3)
- Implement basic canvas with drag-and-drop
- Implement component palette and properties panel
- Implement connection drawing
- Implement save/load functionality
- Integrate with existing IacFactory for code generation

### Phase 2: Deployment Integration (Weeks 4-6)
- Implement Pulumi Automation API integration
- Implement CDK CLI wrapper
- Implement deployment orchestration
- Add real-time progress streaming
- Implement basic error handling

### Phase 3: Monitoring (Weeks 7-8)
- Implement resource state polling
- Implement metrics collection
- Implement monitoring dashboard
- Add real-time updates via WebSocket

### Phase 4: Destruction & Polish (Weeks 9-10)
- Implement destruction workflows
- Add comprehensive error handling
- Implement auto-save and recovery
- Add undo/redo functionality
- Performance optimization
- Security hardening

### Technology Choices Rationale

**Juris.js for UI Framework:**
Juris.js is chosen for its lightweight, declarative approach to building reactive UIs. It provides a simple API for state management and component composition without the overhead of larger frameworks. The canvas will be implemented using SVG for precise control over rendering and interactions.

**FastAPI vs Flask:**
FastAPI is chosen for its native async support (needed for WebSocket and concurrent deployments), automatic API documentation, and Pydantic integration for data validation.

**Pulumi Automation API:**
Using the Automation API instead of CLI allows programmatic control over deployments, better error handling, and integration with the GUI's progress tracking.

**WebSocket for Real-time Updates:**
WebSocket provides bidirectional communication needed for streaming deployment progress and monitoring updates without polling overhead.

### Deployment Considerations

**Development Environment:**
- Frontend: Simple HTTP server or Vite for development
- Backend: uvicorn with --reload
- Use Docker Compose for local development

**Production Deployment:**
- Frontend: Build static assets, serve via nginx or CDN
- Backend: Deploy FastAPI with gunicorn/uvicorn workers
- Use reverse proxy (nginx) for routing
- Implement proper CORS configuration
- Use environment variables for configuration

**Scalability:**
- Backend can scale horizontally with load balancer
- Use Redis for session management across instances
- Consider message queue (RabbitMQ/Redis) for long-running deployments
- Implement caching for frequently accessed data

### Security Considerations

**Authentication & Authorization:**
- Implement user authentication (OAuth2/JWT)
- Implement role-based access control
- Secure API endpoints with authentication middleware
- Implement design ownership and sharing permissions

**Secrets Management:**
- Never store cloud credentials in designs
- Use environment variables or secret management service
- Implement credential encryption at rest
- Use short-lived credentials where possible

**Input Sanitization:**
- Validate all user inputs on both frontend and backend
- Sanitize inputs before displaying in UI (prevent XSS)
- Validate file uploads (type, size, content)
- Implement rate limiting on API endpoints

**Audit Logging:**
- Log all deployment and destruction operations
- Log authentication events
- Log access to sensitive operations
- Implement log retention and rotation policies
