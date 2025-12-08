# IaC Factory GUI - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r gui/backend/requirements.txt
```

### Step 2: Start the Server

```bash
python run_gui.py
```

Or use the startup script:
```bash
./gui/start.sh
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Step 3: Open Your Browser

Navigate to: **http://localhost:8000**

## 🎨 Try It Out!

### Create Your First Infrastructure

1. **Drag a Gateway** from the left palette onto the canvas
2. **Drag a Container** onto the canvas
3. **Drag a Database** onto the canvas
4. **Right-click** the canvas to enter connection mode
5. **Click the Container**, then **click the Gateway** to connect them
6. **Click the Gateway**, then **click the Database** to connect them
7. **Right-click** again to exit connection mode
8. **Click "Generate Code"** to see your infrastructure as code!

### Edit Properties

1. **Click any component** on the canvas
2. Edit its **name**, **domain type**, or **technology** in the right panel
3. Click **Update** to apply changes

### Generate Code

1. Click the **"Generate Code"** button in the top toolbar
2. View tabs for:
   - **Mermaid** - C4 Container diagram
   - **Pulumi** - Python infrastructure code
   - **CDK** - AWS CDK Python code
3. Click **Copy** to copy code to clipboard

## 📖 Key Features

| Feature | How To |
|---------|--------|
| Add Component | Drag from palette to canvas |
| Move Component | Click and drag component |
| Connect Components | Right-click canvas → click source → click destination |
| Edit Properties | Click component/connection → edit in right panel |
| Delete Item | Select item → click Delete button in properties panel |
| Generate Code | Click "Generate Code" button |
| Save Design | Click "Save" button (auto-saves) |

## 🎯 Example Workflow

```
1. Drag "Gateway" → Canvas
2. Drag "Container" → Canvas  
3. Drag "Database" → Canvas
4. Right-click canvas (enter connection mode)
5. Click Container → Click Gateway (creates connection)
6. Click Gateway → Click Database (creates connection)
7. Right-click canvas (exit connection mode)
8. Click Gateway → Edit name to "API Gateway"
9. Click Container → Edit name to "Web App"
10. Click Database → Edit name to "User DB"
11. Click "Generate Code" → View Mermaid/Pulumi/CDK
12. Click "Save" → Design persisted
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn gui.backend.main:app --port 8001
```

### Module Not Found
```bash
# Ensure you're in the project root
cd /path/to/iac-factory

# Reinstall dependencies
pip install -r gui/backend/requirements.txt
```

### Browser Shows Error
- Check server is running (terminal should show "Uvicorn running")
- Try refreshing the page (Cmd+R or Ctrl+R)
- Check browser console for JavaScript errors (F12)

## 📚 Learn More

- **Full Documentation**: See `gui/README.md`
- **Implementation Details**: See `GUI_MVP_COMPLETE.md`
- **API Reference**: See `gui/backend/api_routes.py`

## 🎉 You're Ready!

Start designing your infrastructure visually and generating code automatically!

**Happy Building! 🏗️**
