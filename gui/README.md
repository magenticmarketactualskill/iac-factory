# IaC Factory GUI - Interactive Infrastructure Designer

A visual, drag-and-drop interface for designing cloud infrastructure with automatic code generation for Pulumi, AWS CDK, and Mermaid diagrams.

## Features

✅ **Visual Design Canvas**
- Drag and drop infrastructure components
- Draw connections between components
- Move components around the canvas
- Real-time visual feedback

✅ **Component Library**
- Gateway (API Gateway, Load Balancers)
- Container (Docker, Kubernetes)
- Lambda (Serverless Functions)
- Cache (Redis, Memcached)
- Database (PostgreSQL, MySQL)
- Archive (S3 Glacier, Azure Archive)

✅ **Properties Panel**
- Edit component names, domains, and technologies
- Edit connection labels and protocols
- Real-time validation
- Delete components and connections

✅ **Code Generation**
- Generate Mermaid C4 diagrams
- Generate Pulumi Python code
- Generate AWS CDK Python code
- Copy to clipboard
- Export to files

✅ **Design Management**
- Auto-save designs
- Unsaved changes indicator
- Persistent storage

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. Install Python dependencies:
```bash
pip install -r gui/backend/requirements.txt
```

2. Start the backend server:
```bash
python gui/backend/main.py
```

3. Open your browser to:
```
http://localhost:8000
```

## Usage

### Creating Infrastructure

1. **Add Components**: Drag components from the left palette onto the canvas
2. **Position Components**: Click and drag components to arrange them
3. **Connect Components**: Right-click the canvas to enter connection mode, then click source and destination
4. **Edit Properties**: Click any component or connection to edit its properties in the right panel
5. **Generate Code**: Click "Generate Code" to see Mermaid, Pulumi, and CDK code
6. **Save Design**: Click "Save" to persist your design

### Keyboard Shortcuts

- **Right-click canvas**: Toggle connection mode
- **Click component**: Select and edit properties
- **Drag component**: Move component
- **Delete button**: Remove selected component/connection

### Connection Mode

1. Right-click the canvas to enter connection mode
2. Click the source component
3. Click the destination component
4. Connection is created automatically
5. Right-click again to exit connection mode

## Architecture

```
gui/
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── api_routes.py           # REST API endpoints
│   ├── code_generation.py      # Code generation endpoints
│   ├── design_manager.py       # Design persistence
│   ├── enhanced_factory.py     # Extended IacFactory
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── index.html             # Main HTML page
│   ├── styles.css             # Styling
│   └── app.js                 # Application logic
└── README.md                  # This file
```

## API Endpoints

### Design Management
- `POST /api/designs` - Create new design
- `GET /api/designs/{id}` - Load design
- `PUT /api/designs/{id}` - Update design
- `DELETE /api/designs/{id}` - Delete design
- `GET /api/designs` - List all designs

### Component Operations
- `POST /api/designs/{id}/components` - Add component
- `PUT /api/designs/{id}/components/{name}` - Update component
- `DELETE /api/designs/{id}/components/{name}` - Delete component

### Connection Operations
- `POST /api/designs/{id}/connections` - Add connection
- `PUT /api/designs/{id}/connections/{index}` - Update connection
- `DELETE /api/designs/{id}/connections/{index}` - Delete connection

### Code Generation
- `POST /api/designs/{id}/generate/mermaid` - Generate Mermaid diagram
- `POST /api/designs/{id}/generate/pulumi` - Generate Pulumi code
- `POST /api/designs/{id}/generate/cdk` - Generate CDK code

## Development

### Running in Development Mode

The server runs with auto-reload enabled by default:

```bash
python gui/backend/main.py
```

### Project Structure

- **Backend**: FastAPI REST API with design persistence
- **Frontend**: Vanilla JavaScript with SVG canvas
- **Storage**: JSON files in `designs/` directory

### Adding New Component Types

1. Add component class to `components.py`
2. Add to palette in `index.html`
3. Add default values in `app.js`
4. Update type mapping in `enhanced_factory.py`

## Troubleshooting

### Server won't start
- Check Python version: `python --version` (need 3.8+)
- Install dependencies: `pip install -r gui/backend/requirements.txt`
- Check port 8000 is available

### Components won't drag
- Ensure JavaScript is enabled
- Check browser console for errors
- Try refreshing the page

### Code generation fails
- Ensure design is saved first
- Check that all components have valid properties
- Verify connections reference existing components

## Future Enhancements

The MVP includes core features. Future additions could include:

- Deployment integration (Pulumi Automation API)
- Real-time monitoring of deployed resources
- Resource destruction workflows
- Undo/redo functionality
- Auto-save
- Multi-user collaboration
- Export/import designs
- Template library

## License

MIT License - See parent project for details

## Contributing

This is part of the iac-factory project. See main README for contribution guidelines.
