#!/usr/bin/env python3
"""
Blender 3D Printing Setup Script
================================

This script configures Blender for 3D printing workflows with:
- Fusion 360-style keyboard shortcuts
- Millimeter-based units (1 unit = 1mm)
- 3D printing optimized grid and viewport
- 20mm calibration cube as default object

Usage:
1. Open Blender
2. Go to Scripting tab
3. Open this file (File > Open or text editor)
4. Run Script (Play button or Alt+P)

Or run from command line:
    blender --python setup_3d_printing.py

Author: Nicco Reyes
License: MIT
"""

import bpy
import os


def setup_units():
    """Configure scene units for millimeter-based 3D printing."""
    scene = bpy.context.scene

    # Set metric system with millimeter scale
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001  # 1 unit = 1mm
    scene.unit_settings.length_unit = "MILLIMETERS"
    scene.unit_settings.mass_unit = "GRAMS"
    scene.unit_settings.time_unit = "SECONDS"

    print("✓ Units configured: Metric (Millimeters)")
    print(f"  Scale: 1 unit = {scene.unit_settings.scale_length * 1000:.1f} mm")


def setup_grid():
    """Configure viewport grid for millimeter display."""
    config_count = 0

    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                for space in area.spaces:
                    if space.type == "VIEW_3D":
                        # Grid settings for mm
                        space.overlay.grid_scale = 0.001
                        space.overlay.grid_subdivisions = 10

                        # Enable grid visualizations
                        space.overlay.show_floor = True
                        space.overlay.show_axis_x = True
                        space.overlay.show_axis_y = True
                        space.overlay.show_axis_z = True
                        space.overlay.show_cursor = True
                        space.overlay.show_ortho_grid = True

                        # Measurement overlays
                        space.overlay.show_extra_edge_length = True
                        space.overlay.show_extra_face_area = True
                        space.overlay.show_stats = True

                        # Clipping for small 3D printing objects
                        space.clip_start = 0.0001  # 0.1mm
                        space.clip_end = 10.0  # 10 meters

                        # Gizmos
                        space.show_gizmo = True
                        space.show_gizmo_navigate = True
                        space.show_gizmo_tool = True
                        space.show_gizmo_context = True
                        space.show_gizmo_object_translate = True
                        space.show_gizmo_object_rotate = True
                        space.show_gizmo_object_scale = True

                        config_count += 1

    print(f"✓ Grid configured in {config_count} viewports")
    print(f"  Grid scale: 0.001 (1mm units)")
    print(f"  Subdivisions: 10 (10mm major lines)")


def setup_keymap():
    """Configure Fusion 360-style keyboard shortcuts."""
    keyconfig = bpy.context.window_manager.keyconfigs.active
    km = keyconfig.keymaps.get("3D View")

    if not km:
        print("⚠ Warning: Could not find 3D View keymap")
        return

    shortcuts_added = []

    # F key - Frame Selected
    for kmi in list(km.keymap_items):
        if kmi.type == "F" and not kmi.any:
            km.keymap_items.remove(kmi)
            break
    km.keymap_items.new("view3d.view_selected", "F", "PRESS")
    shortcuts_added.append("F → Frame Selected")

    # G key - Move/Grab
    if not any(
        kmi.type == "G" and kmi.idname == "transform.translate"
        for kmi in km.keymap_items
    ):
        km.keymap_items.new("transform.translate", "G", "PRESS")
        shortcuts_added.append("G → Move")

    # R key - Rotate
    if not any(
        kmi.type == "R" and kmi.idname == "transform.rotate" for kmi in km.keymap_items
    ):
        km.keymap_items.new("transform.rotate", "R", "PRESS")
        shortcuts_added.append("R → Rotate")

    # S key - Scale (remove pie menu if present)
    for kmi in list(km.keymap_items):
        if kmi.type == "S" and not kmi.any:
            km.keymap_items.remove(kmi)
            break
    km.keymap_items.new("transform.resize", "S", "PRESS")
    shortcuts_added.append("S → Scale")

    # HOME key - Frame All
    if not any(
        kmi.type == "HOME" and kmi.idname == "view3d.view_all"
        for kmi in km.keymap_items
    ):
        km.keymap_items.new("view3d.view_all", "HOME", "PRESS")
        shortcuts_added.append("HOME → Frame All")

    # TAB - Edit/Object Mode toggle
    if not any(
        kmi.type == "TAB" and kmi.idname == "object.mode_set" for kmi in km.keymap_items
    ):
        kmi = km.keymap_items.new("object.mode_set", "TAB", "PRESS")
        kmi.properties.mode = "EDIT"
        kmi.properties.toggle = True
        shortcuts_added.append("TAB → Edit/Object Mode")

    print("✓ Keymap configured (Fusion 360 style)")
    for shortcut in shortcuts_added:
        print(f"  {shortcut}")


def setup_navigation():
    """Configure navigation preferences for CAD-style workflow."""
    prefs = bpy.context.preferences.inputs

    # Turntable rotation (CAD-style)
    prefs.view_rotate_method = "TURNTABLE"

    # Orbit around selection
    prefs.use_rotate_around_active = True

    # Zoom to mouse position
    prefs.use_zoom_to_mouse = True

    print("✓ Navigation configured")
    print(f"  Rotation: {prefs.view_rotate_method}")
    print(f"  Orbit around active: {prefs.use_rotate_around_active}")


def create_calibration_cube():
    """Create a 20mm calibration cube."""
    # Delete all existing objects
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    # Create 20mm cube (0.02 units in mm scale)
    bpy.ops.mesh.primitive_cube_add(size=0.02, location=(0, 0, 0.01))
    cube = bpy.context.active_object
    cube.name = "Calibration_Cube_20mm"

    # Add material
    if len(cube.data.materials) == 0:
        material = bpy.data.materials.new(name="3D_Print_Material")
        material.use_nodes = True

        # Set gray color
        principled = material.node_tree.nodes.get("Principled BSDF")
        if principled:
            principled.inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1.0)
            principled.inputs["Roughness"].default_value = 0.5

        cube.data.materials.append(material)

    print(f"✓ Created calibration cube: {cube.name}")
    print(
        f"  Dimensions: {cube.dimensions[0] * 1000:.0f}mm × {cube.dimensions[1] * 1000:.0f}mm × {cube.dimensions[2] * 1000:.0f}mm"
    )


def save_configuration():
    """Save configuration as startup file."""
    bpy.ops.wm.save_homefile()
    bpy.ops.wm.save_userpref()
    print("✓ Configuration saved to startup file")


def main():
    """Main setup function."""
    print("\n" + "=" * 60)
    print("BLENDER 3D PRINTING SETUP")
    print("=" * 60)

    setup_units()
    setup_grid()
    setup_navigation()
    setup_keymap()
    create_calibration_cube()
    save_configuration()

    print("\n" + "=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print("\nYour Blender is now configured for 3D printing!")
    print("\nQuick Reference:")
    print("  F      → Frame Selected")
    print("  HOME   → Frame All")
    print("  G      → Move")
    print("  R      → Rotate")
    print("  S      → Scale")
    print("  TAB    → Edit/Object Mode")
    print("  F3     → Command Search")
    print("\nGrid: 1mm units, 10mm major lines")
    print("Units: Millimeters (mm)")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
