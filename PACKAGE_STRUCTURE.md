# IaC Factory - Package Structure

## Overview

The project is now organized as a proper Python package with correct import paths and module structure.

## Directory Structure

```
iac-factory/
├── __init__.py                    # Main package init
├── base.py                        # IacBase abstract class
├── components.py                  # Component implementations
├── connection.py                  # Connection class
├── factory.py                     # IacFactory orchestrator
├── rules.py                       # Validation rules
├── setup.py                       # Package setup
│
├── gui/                           # GUI package
│   ├── __init__.py               # GUI package init
│   ├── setup.py                  # GUI-specific setup
│   ├── start.sh                  # Startup script
│   ├── README.md                 # GUI documentation
│   │
│   ├── backend/                  # Backend package
│   │   ├── __init__.py          # Backend package init
│   │   ├── main.py              # FastAPI application
│   │   ├── api_routes.py        # REST API endpoints
│   │   ├── code_generation.py   # Code generation endpoints
│   │   ├── design_manager.py    # Design persistence
│   │   ├── enhanced_factory.py  # Enhanced IacFactory
│   │   ├── requirements.txt     # Python dependencies
│   │   └── tests/               # Test suite
│   │       ├── __init__.py
│   │       ├── test_enhanced_factory.py
│   │       └── test_simple_round_trip.py
│   │
│   └── frontend/                 # Frontend assets
│       ├── index.html           # Main HTML
│       ├── styles.css           # Styling
│       └── app.js               # Application logic
│
├── run_gui.py                    # GUI run script (use this!)
├── QUICKSTART.md                 # Quick start guide
├── GUI_MVP_COMPLETE.md           # Implementation summary
└── PACKAGE_STRUCTURE.md          # This file
```

## Import Structure

### Main Package (iac-factory)

```python
# Importing core components
from iac_factory.factory import IacFactory
from iac_factory.components import Gateway, Container, Lambda, Cache, Rdms, Archive
from iac_factory.connection import Connection
from iac_factory.base import IacBase
```

### GUI Backend

```python
# From within gui/backend modules
from gui.backend.design_manager import DesignManager
from gui.backend.enhanced_factory import EnhancedIacFactory
from gui.backend.api_routes import router

# Importing iac-factory components
from iac_factory.factory import IacFactory
from iac_factory.components import Gateway, Container, Lambda
```

## Running the Application

### Method 1: Using run_gui.py (Recommended)

```bash
python run_gui.py
```

This script:
- Sets up the Python path correctly
- Imports the FastAPI app
- Starts uvicorn with hot reload
- Works from any directory

### Method 2: Using start.sh

```bash
./gui/start.sh
```

This script:
- Creates a virtual environment
- Installs dependencies
- Runs the application
- Good for first-time setup

### Method 3: Direct Module Execution

```bash
# From project root
python -m gui.backend.main
```

## Python Path Setup

The project uses the following strategy for imports:

1. **Project Root**: Added to `sys.path` in run scripts
2. **Relative Imports**: Used within packages
3. **Absolute Imports**: Used from project root
4. **Fallback Imports**: Try-except blocks for flexibility

### Example from main.py:

```python
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Now imports work
from gui.backend.api_routes import router
from iac_factory.factory import IacFactory
```

## Package Installation

### Development Installation

```bash
# Install main package in editable mode
pip install -e .

# Install GUI package in editable mode
pip install -e gui/
```

### Production Installation

```bash
# Install from source
pip install .

# Or install GUI separately
pip install gui/
```

## Module Dependencies

### gui.backend.main
- Depends on: `api_routes`, `code_generation`
- External: `fastapi`, `uvicorn`

### gui.backend.api_routes
- Depends on: `design_manager`
- External: `fastapi`, `pydantic`

### gui.backend.code_generation
- Depends on: `design_manager`, `enhanced_factory`
- Depends on: `factory`, `components` (from main package)
- External: `fastapi`

### gui.backend.enhanced_factory
- Depends on: `factory`, `components`, `connection` (from main package)
- External: None (uses stdlib only)

### gui.backend.design_manager
- Depends on: None
- External: None (uses stdlib only)

## Testing

### Running Tests

```bash
# Run all tests
pytest gui/backend/tests/

# Run specific test
python gui/backend/tests/test_simple_round_trip.py

# With coverage
pytest --cov=gui.backend gui/backend/tests/
```

### Test Structure

```
gui/backend/tests/
├── __init__.py
├── test_enhanced_factory.py      # Property-based tests
└── test_simple_round_trip.py     # Simple unit tests
```

## Configuration Files

### gui/backend/requirements.txt
Python dependencies for the backend:
- fastapi
- uvicorn
- pydantic
- python-multipart
- pytest (dev)
- hypothesis (dev)

### gui/setup.py
Package metadata and dependencies for GUI package

### setup.py (root)
Package metadata for main iac-factory package

## Static Files

### Frontend Assets
Located in `gui/frontend/`:
- `index.html` - Main UI
- `styles.css` - Styling
- `app.js` - Application logic

Served by FastAPI at `/static/`

### Design Storage
Located in `designs/` (created automatically):
- JSON files for each design
- Named by design ID
- Managed by DesignManager

## Environment Variables

Currently none required. Future additions might include:

```bash
# Example future env vars
IAC_GUI_PORT=8000
IAC_GUI_HOST=0.0.0.0
IAC_DESIGNS_DIR=./designs
IAC_DEBUG=true
```

## Troubleshooting

### Import Errors

If you see `ImportError: No module named 'gui'`:

```bash
# Ensure you're running from project root
cd /path/to/iac-factory

# Use the run script
python run_gui.py
```

### Module Not Found

If you see `ModuleNotFoundError: No module named 'factory'`:

```bash
# The main iac-factory package needs to be importable
# Ensure you're in the project root
pwd  # Should show .../iac-factory

# Check Python path
python -c "import sys; print(sys.path)"
```

### Relative Import Errors

If you see `ImportError: attempted relative import with no known parent package`:

- Don't run modules directly (e.g., `python gui/backend/main.py`)
- Use the run script: `python run_gui.py`
- Or use module syntax: `python -m gui.backend.main`

## Best Practices

1. **Always run from project root**: `cd /path/to/iac-factory`
2. **Use run_gui.py**: It handles path setup correctly
3. **Import from package root**: `from gui.backend.X import Y`
4. **Add __init__.py**: Every directory that's a package needs one
5. **Use absolute imports**: Avoid relative imports across packages

## Future Improvements

- [ ] Add proper package versioning
- [ ] Create wheel distribution
- [ ] Add entry points for CLI
- [ ] Separate frontend build process
- [ ] Add configuration file support
- [ ] Environment-based settings
- [ ] Docker containerization
- [ ] CI/CD pipeline

## Summary

The package is now properly structured with:

✅ Correct `__init__.py` files
✅ Proper import paths
✅ Run script with path setup
✅ Modular architecture
✅ Clear dependencies
✅ Test structure
✅ Documentation

**To run**: `python run_gui.py` from project root!
