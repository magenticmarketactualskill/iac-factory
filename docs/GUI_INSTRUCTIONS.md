# 🎨 IaC Factory GUI - Complete Instructions

## 🚀 Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip install -r gui/backend/requirements.txt
```

### 2. Start the Server
```bash
python run_gui.py
```

### 3. Open Your Browser
```
http://localhost:8000
```

That's it! The GUI is now running. 🎉

---

## 📚 What You Get

### Visual Infrastructure Designer
- **Drag & Drop**: Add components from the palette
- **Connect**: Draw connections between components
- **Edit**: Modify properties in real-time
- **Generate**: Create Mermaid, Pulumi, and CDK code

### Component Library
- 🌐 **Gateway** - API Gateways, Load Balancers
- 📦 **Container** - Docker, Kubernetes
- λ **Lambda** - Serverless Functions
- ⚡ **Cache** - Redis, Memcached
- 🗄️ **Database** - PostgreSQL, MySQL
- 📚 **Archive** - S3 Glacier, Azure Archive

### Code Generation
- **Mermaid** - C4 Container diagrams
- **Pulumi** - Python infrastructure code
- **AWS CDK** - Python CDK code

---

## 🎯 How to Use

### Adding Components

1. **Drag** a component from the left palette
2. **Drop** it onto the canvas
3. **Move** it by clicking and dragging

### Connecting Components

1. **Right-click** the canvas (enters connection mode)
2. **Click** the source component
3. **Click** the destination component
4. **Right-click** again to exit connection mode

### Editing Properties

1. **Click** any component or connection
2. **Edit** properties in the right panel
3. **Click Update** to apply changes

### Generating Code

1. **Click** the "Generate Code" button
2. **View** tabs for Mermaid, Pulumi, and CDK
3. **Copy** code to clipboard
4. **Use** in your infrastructure projects

### Saving Your Work

- **Auto-save**: Changes are tracked automatically
- **Manual save**: Click the "Save" button
- **Indicator**: Orange dot (●) shows unsaved changes

---

## 📁 Project Structure

```
iac-factory/
├── run_gui.py              ← Start here!
├── gui/
│   ├── backend/            ← Python API
│   │   ├── main.py
│   │   ├── api_routes.py
│   │   ├── code_generation.py
│   │   ├── design_manager.py
│   │   └── enhanced_factory.py
│   └── frontend/           ← Web UI
│       ├── index.html
│       ├── styles.css
│       └── app.js
└── designs/                ← Saved designs (auto-created)
```

---

## 🔧 Advanced Usage

### Running with Custom Port

```bash
# Edit run_gui.py and change:
uvicorn.run(app, host="0.0.0.0", port=8080)  # Use 8080 instead
```

### Using Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Install and run
pip install -r gui/backend/requirements.txt
python run_gui.py
```

### Development Mode

```bash
# Server auto-reloads on code changes
python run_gui.py

# Edit files in gui/backend/ or gui/frontend/
# Browser will reflect changes automatically
```

---

## 🎨 UI Features

### Canvas
- **Grid background** for alignment
- **Drag components** to reposition
- **Click to select** components/connections
- **Right-click** for connection mode

### Component Palette (Left)
- **Grouped by type** (Gateway, Process, Store)
- **Drag to canvas** to add
- **Icons** for visual identification

### Properties Panel (Right)
- **Edit name** of components
- **Change domain** (Public, Web, Application, Data)
- **Set technology** (Docker, Redis, etc.)
- **Update connections** (label, protocol)
- **Delete** button for removal

### Code Viewer Modal
- **Three tabs** (Mermaid, Pulumi, CDK)
- **Syntax highlighting** for readability
- **Copy button** for each format
- **Close** with X or click outside

---

## 🐛 Troubleshooting

### Server Won't Start

**Problem**: `ModuleNotFoundError`
```bash
# Solution: Install dependencies
pip install -r gui/backend/requirements.txt
```

**Problem**: `Port already in use`
```bash
# Solution: Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

### Components Won't Drag

**Problem**: JavaScript not loading
```bash
# Solution: Hard refresh browser
Cmd+Shift+R (Mac) or Ctrl+Shift+R (Windows)
```

### Code Generation Fails

**Problem**: No design loaded
```bash
# Solution: Add components first, then click Generate
# The app auto-creates a design on first component add
```

### Import Errors

**Problem**: `No module named 'gui'`
```bash
# Solution: Run from project root
cd /path/to/iac-factory
python run_gui.py
```

---

## 📖 API Reference

### Design Management
- `POST /api/designs` - Create design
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
- `POST /api/designs/{id}/generate/mermaid` - Generate Mermaid
- `POST /api/designs/{id}/generate/pulumi` - Generate Pulumi
- `POST /api/designs/{id}/generate/cdk` - Generate CDK

---

## 💡 Tips & Tricks

### Keyboard Shortcuts
- **Right-click canvas**: Toggle connection mode
- **Click component**: Select and edit
- **Drag component**: Move position
- **Cmd/Ctrl + C**: Copy code (when in code viewer)

### Best Practices
1. **Name components clearly**: Use descriptive names
2. **Group by domain**: Keep related components together
3. **Label connections**: Describe the relationship
4. **Save often**: Click save after major changes
5. **Generate early**: Check code output frequently

### Example Workflow
```
1. Drag Gateway → Canvas
2. Drag Container → Canvas
3. Drag Database → Canvas
4. Right-click → Connection mode
5. Click Container → Click Gateway
6. Click Gateway → Click Database
7. Right-click → Exit connection mode
8. Click each component → Edit names
9. Click "Generate Code"
10. Copy Pulumi code
11. Click "Save"
```

---

## 📚 Documentation

- **QUICKSTART.md** - 3-step quick start
- **GUI_MVP_COMPLETE.md** - Implementation details
- **PACKAGE_STRUCTURE.md** - Package organization
- **PACKAGE_FIXED.md** - Import fixes
- **gui/README.md** - Detailed GUI docs

---

## 🎓 Learning Resources

### Understanding the Code

**Frontend (JavaScript)**
- `gui/frontend/app.js` - Main application logic
- State management, drag-and-drop, API calls

**Backend (Python)**
- `gui/backend/main.py` - FastAPI server
- `gui/backend/api_routes.py` - REST endpoints
- `gui/backend/code_generation.py` - Code generators

### Extending the GUI

**Add a Component Type**:
1. Add to `components.py` in main package
2. Add to palette in `gui/frontend/index.html`
3. Add defaults in `gui/frontend/app.js`

**Add an API Endpoint**:
1. Add route in `gui/backend/api_routes.py`
2. Update `gui/backend/main.py` if needed
3. Call from `gui/frontend/app.js`

---

## 🚀 What's Next?

The MVP is complete! Future enhancements could include:

- [ ] **Deployment**: Integrate Pulumi Automation API
- [ ] **Monitoring**: Real-time resource status
- [ ] **Destruction**: Clean up deployed resources
- [ ] **Undo/Redo**: Command pattern implementation
- [ ] **Templates**: Pre-built architecture patterns
- [ ] **Collaboration**: Multi-user editing
- [ ] **Export/Import**: Share designs as files
- [ ] **Validation**: Real-time error checking

---

## ✅ Checklist

Before you start:
- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r gui/backend/requirements.txt`)
- [ ] In project root directory
- [ ] Port 8000 available

To run:
- [ ] Execute `python run_gui.py`
- [ ] Open `http://localhost:8000`
- [ ] Start designing!

---

## 🎉 You're Ready!

The IaC Factory GUI is a complete, working application for visual infrastructure design with automatic code generation.

**Start designing your infrastructure now!**

```bash
python run_gui.py
```

**Happy Building! 🏗️**
