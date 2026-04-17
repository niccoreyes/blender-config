# Blender 3D Printing Configuration

A complete Blender configuration optimized for 3D printing workflows with Fusion 360-style shortcuts and millimeter-based units.

## 🎯 Purpose

This repository contains a curated Blender configuration that transforms Blender into a CAD-like environment suitable for precise 3D printing work.

## ✨ Features

- **Fusion 360-Style Keymap**: CAD-friendly shortcuts (F, G, R, S, HOME)
- **Millimeter Units**: 1 Blender unit = 1mm for precise measurements
- **3D Printing Grid**: Grid lines every 1mm, major lines every 10mm
- **20mm Calibration Cube**: Default startup scene with standard test cube
- **Measurement Overlays**: Edge lengths and face areas visible during transforms
- **Statistics Display**: Real-time vertex/edge/face/triangle counts
- **Optimized Viewport**: Clipping planes set for 0.1mm - 10m range

## 🚀 Quick Start

### Prerequisites

- Blender 3.0+ (tested with Blender 5.1)
- [BlenderMCP](https://github.com/ahujasid/blender-mcp) (optional, for AI integration)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/niccoreyes/blender-config.git
cd blender-config
```

2. Import the keymap in Blender:
   - Edit → Preferences → Keymap → Import
   - Select `keymaps/fusion360_style.py`

3. Or run the setup script:
   - Open Blender
   - Go to Scripting tab
   - Open `scripts/setup_3d_printing.py`
   - Run the script

## 📁 Repository Structure

```
blender-config/
├── README.md                    # This file
├── CONFIGURATION.md             # Detailed configuration guide
├── LICENSE                      # MIT License
├── keymaps/
│   └── fusion360_style.py      # Exported keymap preset
└── scripts/
    └── setup_3d_printing.py    # Automated setup script
```

## ⌨️ Keyboard Shortcuts

### Navigation (Fusion 360 Style)

| Key | Action | Description |
|-----|--------|-------------|
| **F** | Frame Selected | Zoom to selected object |
| **HOME** | Frame All | Show entire scene |
| **G** | Move/Grab | Translate object |
| **R** | Rotate | Rotate object |
| **S** | Scale | Scale object |
| **TAB** | Mode Toggle | Switch Edit/Object mode |
| **X** | Delete | Remove with confirmation |
| **A** | Select All | Toggle select all |
| **ESC** | Cancel | Cancel current operation |

### View Navigation

- **Middle Click + Drag**: Orbit/Rotate view
- **Shift + Middle Click + Drag**: Pan view
- **Scroll Wheel**: Zoom
- **Numpad 5**: Toggle orthographic/perspective view

### Command Search

- **F3**: Open Operator Search (Blender's command palette)
  - Search for any Blender function
  - Type to filter commands
  - Press Enter to execute

## 📐 Unit System

- **System**: Metric
- **Scale**: 1 unit = 1 millimeter
- **Length Unit**: Millimeters (mm)
- **Grid Scale**: 0.001 (1mm per unit)
- **Grid Subdivisions**: 10 (major lines every 10mm)

## 🎨 Viewport Configuration

### Grid
- 1mm subdivisions for precise modeling
- 10mm major lines for easy measurement
- X/Y/Z axes visible
- Ortho grid enabled

### Clipping Planes
- **Clip Start**: 0.1mm (handles very small details)
- **Clip End**: 10m (sufficient for 3D printing)

### Overlays
- ✅ Edge lengths displayed
- ✅ Face areas displayed
- ✅ Statistics (verts/edges/faces/tris)
- ✅ Gizmos always visible (translate/rotate/scale)

## 🔧 Customization

### Modifying the Configuration

1. **Edit Preferences**: Edit → Preferences
2. **Keymap**: Modify shortcuts in the Keymap section
3. **Units**: Change in Scene Properties → Units
4. **Grid**: Adjust in Viewport Overlays

### Exporting Your Own Keymap

```python
import bpy
bpy.ops.preferences.keyconfig_export(filepath='/path/to/your_keymap.py')
```

## 📝 Notes

- Configuration is saved as Blender's startup file
- All future Blender sessions will use these settings
- To reset to factory defaults: File → Defaults → Load Factory Settings

## 🤝 Contributing

Feel free to fork this repository and customize for your workflow. Pull requests welcome!

## 📄 License

MIT License - See LICENSE file for details

## 🔗 Resources

- [Blender Documentation](https://docs.blender.org/)
- [BlenderMCP](https://github.com/ahujasid/blender-mcp) - AI integration
- [3D Printing Best Practices](https://www.blender.org/)

---

**Created for precision 3D printing workflows** 🖨️
