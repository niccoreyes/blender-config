# Detailed Configuration Guide

This document provides step-by-step instructions for manually configuring Blender for 3D printing workflows.

## Table of Contents

1. [Unit System Configuration](#unit-system-configuration)
2. [Grid Configuration](#grid-configuration)
3. [Keymap Configuration](#keymap-configuration)
4. [Viewport Configuration](#viewport-configuration)
5. [3D Printing Scene Setup](#3d-printing-scene-setup)
6. [Automation Script](#automation-script)

---

## Unit System Configuration

### Step 1: Set Metric Units with Millimeter Scale

1. Open Blender
2. Go to **Scene Properties** ( Properties panel on the right)
3. Expand **Units** section
4. Configure:
   - **Unit System**: `Metric`
   - **Unit Scale**: `0.001` (1 unit = 1mm)
   - **Length**: `Millimeters`
   - **Mass**: `Grams`
   - **Time**: `Seconds`

### Verification

After setting:
- Transform panel shows values in mm (e.g., "10 mm" instead of "0.01 m")
- Grid adapts to millimeter scale
- Measurements display in mm

---

## Grid Configuration

### Step 2: Configure Grid for Millimeter Display

1. In the **3D Viewport**, press **N** to open the sidebar
2. Go to **View** tab
3. Under **View Lock**:
   - Check relevant lock options as needed
4. Under **View Number** (older Blender) or use **Viewport Overlays**:

### Using Viewport Overlays (Blender 3.0+)

1. In 3D Viewport, look for **Viewport Overlays** dropdown (top-right)
2. Configure:
   - **Scale**: `0.001` (for 1mm units)
   - **Subdivisions**: `10` (major lines every 10mm)
3. Enable:
   - ✅ **Floor**
   - ✅ **X Axis**
   - ✅ **Y Axis**
   - ✅ **Z Axis**

### Step 3: Adjust Viewport Clipping

For small 3D printing objects:

1. Press **N** → **View** tab
2. Set **Clip Start**: `0.0001` (0.1mm)
3. Set **Clip End**: `10` (10 meters)

This prevents clipping issues with small parts while allowing larger assemblies.

---

## Keymap Configuration

### Step 4: Configure Fusion 360-Style Shortcuts

1. Go to **Edit** → **Preferences** → **Keymap**
2. Search for "3D View" in the keymap list
3. Expand **3D View** section

#### Add Frame Selected (F key)

1. Click **Add New** button
2. Set:
   - **Key**: `F`
   - **Operator**: `view3d.view_selected`
3. Remove any conflicting F key bindings

#### Add Move (G key)

1. Ensure `G` key is bound to `transform.translate`
2. If not, add it:
   - **Key**: `G`
   - **Operator**: `transform.translate`

#### Add Rotate (R key)

1. Ensure `R` key is bound to `transform.rotate`
2. If not, add it:
   - **Key**: `R`
   - **Operator**: `transform.rotate`

#### Add Scale (S key)

1. Remove existing S key bindings (may be pie menu)
2. Add:
   - **Key**: `S`
   - **Operator**: `transform.resize`

#### Add Frame All (HOME key)

1. Ensure `Home` key is bound to `view3d.view_all`
2. Add if missing:
   - **Key**: `HOME`
   - **Operator**: `view3d.view_all`

### Step 5: Configure Navigation Preferences

1. Go to **Edit** → **Preferences** → **Input**
2. Set:
   - **View Rotate Method**: `Turntable`
   - ✅ **Orbit Around Selection**
   - ✅ **Zoom to Mouse Position**
   - **Select With**: `Left` (optional, for CAD feel)

---

## Viewport Configuration

### Step 6: Enable 3D Printing Overlays

1. Open **Viewport Overlays** (top-right of 3D Viewport)
2. Under **Mesh Edit Mode**:
   - ✅ **Edge Length**
   - ✅ **Face Area**
3. Under **Statistics**:
   - ✅ **Show Statistics**

### Step 7: Configure Gizmos

1. Press **N** → **View** tab
2. Under **Gizmo**:
   - ✅ **Navigate**
   - ✅ **Active Object** (Translate, Rotate, Scale)
   - ✅ **Active Tool**

---

## 3D Printing Scene Setup

### Step 8: Create Calibration Cube

1. Delete default cube (if present)
2. Add → Mesh → Cube
3. In the **Add Cube** dialog (bottom-left):
   - **Size**: `0.02` (20mm in our scale)
4. Press **G** → **Z**, type `0.01`, press **Enter**
   - This places the cube sitting on the grid (Z=10mm center at Z=10mm)
5. Rename to "Calibration_Cube_20mm"

### Step 9: Add Material

1. Select the cube
2. Go to **Material Properties**
3. Click **New**
4. Name: "3D_Print_Material"
5. Set:
   - **Base Color**: Gray (0.8, 0.8, 0.8)
   - **Roughness**: 0.5

---

## Automation Script

### Complete Setup Script

```python
import bpy

# Configure scene units
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 0.001
scene.unit_settings.length_unit = 'MILLIMETERS'

# Configure grid
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == 'VIEW_3D':
            for space in area.spaces:
                if space.type == 'VIEW_3D':
                    space.overlay.grid_scale = 0.001
                    space.overlay.grid_subdivisions = 10
                    space.overlay.show_floor = True
                    space.overlay.show_axis_x = True
                    space.overlay.show_axis_y = True
                    space.overlay.show_axis_z = True
                    space.clip_start = 0.0001
                    space.clip_end = 10.0

# Save as startup
bpy.ops.wm.save_homefile()
bpy.ops.wm.save_userpref()
print("3D printing configuration applied!")
```

### Running the Script

1. Open Blender
2. Go to **Scripting** workspace
3. Create new text file
4. Paste the script
5. Click **Run Script**

---

## Save Configuration

### Step 10: Save as Startup File

1. Configure everything as desired
2. **File** → **Defaults** → **Save Startup File**
3. **File** → **Defaults** → **Save Preferences**

This ensures all future Blender sessions start with these settings.

---

## Verification Checklist

- [ ] Units show in millimeters (mm)
- [ ] Grid shows 1mm subdivisions
- [ ] F key frames selected object
- [ ] G key enters move mode
- [ ] R key enters rotate mode
- [ ] S key enters scale mode
- [ ] HOME key frames all
- [ ] 20mm calibration cube present
- [ ] Statistics visible in viewport
- [ ] Gizmos visible on selected object

---

## Troubleshooting

### Grid not showing mm units

**Solution**: Ensure `scene.unit_settings.scale_length = 0.001` and `space.overlay.grid_scale = 0.001`

### Shortcuts not working

**Solution**: Check Keymap preferences. Ensure no conflicts exist. Try restoring keymap and re-applying.

### Clipping issues with small objects

**Solution**: Reduce clip_start to 0.0001 (0.1mm)

### Measurements not displaying

**Solution**: Enable "Edge Length" and "Face Area" in Viewport Overlays

---

## Advanced Customization

### Custom Quick Menu (Q key)

1. Edit → Preferences → Keymap
2. Find "Quick Menu" (wm.call_menu with name VIEW3D_MT_snap)
3. Customize or create your own menu with frequent 3D printing operations

### Command Search (F3)

Blender's built-in command search (F3) searches all operators. Useful for:
- Finding obscure functions
- Discovering new features
- Quick access without memorizing shortcuts

Type partial names to filter (e.g., "bevel", "export", "stl")

---

## Export Settings for 3D Printing

### Recommended Export Settings (STL)

1. File → Export → STL
2. Settings:
   - **Scale**: 1.0 (our mm units export correctly)
   - **Selection Only**: As needed
   - **Apply Modifiers**: ✅ (recommended)
   - **Y Up**: Depends on your slicer (usually keep default)

### Common Slicer Requirements

| Slicer | Coordinate System | Notes |
|--------|------------------|-------|
| **Cura** | Y-up | Default Blender export works |
| **PrusaSlicer** | Y-up | Default Blender export works |
| **Bambu Studio** | Y-up | Default Blender export works |

---

**End of Configuration Guide**
