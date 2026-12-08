"""Genuine OpenSCAD views of the connector-free six-tray MAXIMERA preset."""
from pathlib import Path
import argparse
import tempfile

from scripts.chamfer_docs import uniform_frame
from scripts.organizer_cli import openscad_render, require_render_ok

PRESET = "MAXIMERA Cutlery (6 Trays)"
PREFIX = "maximera-6-trays"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("docs/images/cad"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    pitch = 474 / 13
    mid_height = 77 / 2  # 67 mm drawer inside + 10 mm above rim
    # Full assembly center includes three 7-mm gaps along Y.
    views = [
        ("3d", (101.5,247.5,mid_height,58,0,35,1600), 0,1,1),
        ("top", (101.5,247.5,mid_height,0,0,0,1550), 0,1,1),
        ("side", (101.5,247.5,mid_height,90,0,90,1550), 0,1,1),
        ("front", (94.5,pitch,mid_height,90,0,0,850), 1,12,1),
        ("rear1", (94.5,pitch,mid_height,58,0,35,850), 1,1,1),
        ("rear2", (94.5,pitch,mid_height,58,0,35,850), 1,3,1),
        ("middle-outer", (31.5,3.5*pitch,mid_height,58,0,35,1000), 1,5,1),
        ("middle-center", (31.5,3.5*pitch,mid_height,58,0,35,1000), 1,5,2),
        ("front-tray", (94.5,pitch,mid_height,58,0,35,850), 1,12,1),
        ("front-underside", (94.5,pitch,30,145,0,35,850), 1,12,1),
    ]
    with tempfile.TemporaryDirectory() as folder:
        for label,camera,mode,row,col in views:
            raw = Path(folder) / (label + ".png")
            result = openscad_render(raw, {
                "Output_mode": mode, "Selected_row": row, "Selected_column": col,
                "Connectors_enabled": False, "Preview_separation_mm": 7 if mode == 0 else 0,
                "Render_facets": 48,
            }, image_focus=camera, image_ortho=True, image_render=mode == 1,
                preset_name=PRESET, timeout=300)
            require_render_ok(result, raw)
            dest = args.output / f"{PREFIX}-{label}.png"
            uniform_frame(raw, name=label).save(dest, optimize=True)
            print("Rendered", dest)

if __name__ == "__main__":
    main()
