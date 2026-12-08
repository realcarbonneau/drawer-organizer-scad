# Drawer Organizer development guidelines

## Version and Git policies

- Use `drawer-organizer-vN.scad` and `drawer-organizer-vN.json` together. Increase **N** once for each new functional release; **v12 is the current release; keep subsequent refinements on v12 until the next functional release is explicitly requested**. Documentation/checkpoint commits do not increment the functional version.
- Maintain only the latest SCAD/JSON pair at the branch root; older work belongs to Git history, **not a `versions/` directory**. Do not generate release ZIPs; use GitHub's repository download.
- Keep unfinished geometry on WIP branches. Promote reviewed releases to the default `main` branch. Release a WIP branch as a **single squash-equivalent commit** on the existing `main` parent when requested, without rewriting previous `main` history or adding `Co-authored-by` trailers.
- **Push a checkpoint frequently**, not just when a release is ready: after meaningful implementation milestones, before major refactors, and before expensive renders/testing. A WIP checkpoint may contain an incomplete design, but describe its status plainly. After any sync interruption, inspect the branch and resume from the newest surviving checkpoint.
- Update the README, preset, tests, and gallery with each significant geometry change, and verify Markdown uses unescaped backticks and fenced code blocks.

## Drawer Customizer names and profiles

- Put `Straight_edges` first in Drawer dimensions, unchecked by default. When checked it overrides the effective floor width with the top inside width.
- Consistently use `Drawer_top_inside_width_mm`, `Drawer_floor_inside_width_mm`, `Drawer_inside_length_mm` and `Drawer_inside_height_mm`. The inside height goes to the drawer rim.
- The `Metal Cabinet Drawer` preset is **315 × 460 × 100 mm inside, plus 15 mm above the rim (115 mm total printed height)**, straight-sided, with the drawer's outer floor corner radius at 0 mm, a five-piece layout, 1 mm elephant-foot relief and 30 mm internal tray bottom fillet, no access cutouts. Both metal cabinet presets use six logical columns and six rows; the **Metal Cabinet Drawer (7 Trays)** preset changes only Row_01 and Row_06 from 1 to 2, retaining Row_02 as continuation. Its connector-free export must contain three unique tray STLs and seven placements (2 rear, 3 middle, 2 front).
- The wall taper uses **only measured top/floor inside widths and drawer inside height**. The lower chamfer is a separate relief starting at the measured tapered wall's lower crest; its rise is the larger of drawer-floor clearance or elephant-foot relief. A 315/314 mm top/floor drawer with a 10 mm corner radius must render. Do not use side widening to validate a corner chamfer.

- All MAXIMERA presets (original five-tray and six-tray with/without connectors) use 67 mm drawer inside height plus 10 mm above the rim, giving 77 mm total height. The Metal Cabinet Drawer presets remain 100 mm plus 15 mm. Regenerate both MAXIMERA galleries and STL collections whenever these dimensions change.
- The new MAXIMERA six-tray variation uses 13 logical rows (2+2+7+2), unchanged nominal sidewall slope, 17 mm lower relief, automatic R19 without connectors or R30 with connectors. Only the connector-free variant is exported; keep the original five-tray presets and files unchanged. The centered access cutout is row 8.

## Geometry and UI invariants

- Top-down drawer orientation: row 1 = REAR/farthest; column 1 = LEFT. A **Continue previous** row dropdown value extends the preceding group. Invalid selected parts and row splits that exceed Grid_columns print a helpful message and generate no geometry, without assertions.
- Use **2 mm walls and base**, a 20 mm default inside bottom radius (0 = automatic minimum), and 0.6 mm soft exposed-edge radius by default, capped below half the thickness. Maintain the uniform bottom inside fillet, no top internal horizontal ledges, and bottom exterior clearance chamfers.
- Drawer sides may widen, stay straight, or narrow toward the top. The default-off `Straight_edges` Customizer checkbox forces the effective floor width to equal the top width, regardless of the entered floor width. Equal and reversed widths must not be rejected. For zero/negative widening, inset the lower exterior corner chamfer rather than forcing an outward wall slope. Front/rear ends have no metal-side taper. Exterior lip ramp starts at drawer rim; inner ramp starts one base thickness higher and stays sloped through the top.
- The rounded access cutout specifies a BASE gap measured at the unrounded riser/floor intersections; by default two tangent R10 transitions are applied afterward. The base gap and angle are unrestricted numeric inputs, including zero, with safe degeneracy handling. One checkbox per row controls the cutouts on interior dividers only.
- The full-layout mode shows the Loose_connector_quantity dogbones in a right-side Y column. The separate selected-tray and connector-only exports are unchanged.
- Both connector envelopes use the PR8 effective circular fillet, with exact offsets B for the socket roof and B+Connector_top_clearance_mm for the male; automatic radius minimum is max(B,CHAMFER_Z+B), with no independent lobe-reduction scaling.
- The dogbone uses two round heads plus a rectangular center and presses upward from underneath. It has no locking feature. Apply the adjustable bottom-only socket entrance chamfer to the straight web sides and rounded lobe (including the mouth lips), and a matching bottom-only inset to loose dogbone printing feet. Preserve unchanged fitting dimensions above the first layers, a blind roof, floor clearance, and adequate wall stock. Clamp the relief when necessary to protect the roof.
- Preserve ONE identical geometry path for both OpenSCAD F5 preview and F6 render. Do not call `render()` automatically, and do not implement a simplified `$preview` model. Avoid multiplying intersections in repeatable features (e.g. each female socket is a single manifold polyhedron), and test F5 CSG normalization without claiming this measures interactive orbit performance.

## Quality and review checks

1. Run `make check` on OpenSCAD 2021.01, and verify the current SCAD and JSON agree.
2. Confirm five individual tray STL bodies are watertight, no solid extends below z=0, and all default cutouts stay in inner divider walls.
3. Inspect **actual mesh screenshots** for full layout, both end trays, a middle tray, upper outer/inner corners, bottom fillet, cutout lower/upper transitions, rim cross-section, dogbone, and blind seats.
4. Test rim angles 25°/35°/45°/60°/75° and independent tray heights 10/18 mm; verify that projection is derived from height / tan(angle). Test cutouts at 0°/45°/60°/75°/90° and gap=0, row splits 4/5/6 both with matching and insufficient Grid_columns (non-fatal empty geometry), preview gaps 0/1/12/50 mm, invalid selections, and 1×1 grid.
5. Push WIP commits during implementation, including screenshots or CI preview artifacts, before further modifications. Use `main` for completed releases and WIP branches for later experimental iterations.
6. A watertight STL alone does **not** prove clearance, print quality, wall minimum everywhere, or the physical snap-fit; verify with physical test prints.
### v12 connector checkpoint

Use `Connector_center_thickness_mm = 4`, `Connector_diameter_protrusion_mm = 1` (radius increase on **each** side, yielding a 6 mm lobe), and `Connector_height_mm = 6`. The free straight section is 2× the 2 mm tray wall, so each tray receives 2 mm of the center bar. Render real STLs and verify pocket clearance before promoting v12.

## v12 connector tolerance controls

- `Connector_side_clearance_total_mm = 0.2`: female cavity is **0.1 mm larger on each side**, not 0.2 mm per side. Male dimensions remain unchanged.
- `Connector_top_clearance_mm = 1`: female roof is **1 mm higher** than the matching truncated male top wherever the connector has solid height; still a blind underside pocket.
- Test the socket roof for minimum floor stock when changing top clearance; verify clearances at the lobes and test-print.

## Rim parameter and Customizer invariant

- Expose **Tray_height_above_rim_mm** and **Print_overhang_angle_deg**, never a redundant projection control. Compute horizontal lip run from the two inputs, preserving exact height and slope.
- The drawer's **Drawer_floor_corner_radius_mm** sets lower exterior clearance; combine it with elephant-foot relief using their maximum rise, and derive the horizontal run from print angle. The lower foot may always move inward even on straight sides. Reject only geometrically impossible **vertical** clearances or unsafe walls, not insufficient side widening.
- The inner-bottom radius uses an OpenSCAD Customizer slider (0..100 mm); circular keepout wedges independently round the sidewalls and may meet at a narrow central valley. Avoid global 2D morphological opening: it introduces a square ledge at the fixed lower/upper cavity splice and can fill a narrow tray instead of rounding it. The min-width condition must not reject radius 30 in a 63 mm nominal tray; enforce vertical room, clearances, and watertightness instead.
- The protected connector socket roof determines the mandatory minimum inner-bottom fillet radius (at least Base_thickness_mm). `Inner_bottom_radius_mm=0` uses this automatic minimum; explicit values may only increase it. Nonzero values below minimum must echo a warning and clamp UP to the structural minimum. Larger radii progressively increase the blind socket and matching male head profile; connector clearances and minimum floor thickness remain protected. Keep the cutout's convex ridge fillet entirely above that larger bottom fillet. If the tray width or height cannot accommodate these envelopes, report a nonfatal configuration mismatch rather than deleting essential material.
- Use capitalized public Customizer identifiers (and matching JSON/test selectors). Keep section names and help text concise; no obsolete numeric-continuation explanations.
- Confirm CI passes on WIP before promoting a new functional change to `main`.

## v12 shared circular-profile invariant

The PR8 analytic inner fillet centre is the sole source for the connector profiles: `inner_fillet_center_x(false,false)` and `inner_fillet_center_z()`. Do not recompute another centre for the socket or male dogbone. The socket arc has radius `INNER_BOTTOM_R+B`; the male arc has radius `INNER_BOTTOM_R+B+SOCKET_TOP_CLEARANCE`; all share the same centre. Tests must examine exported STL arc points (not only code strings), confirm R12/R20/R30 single-body watertight trays, verify nominal height limits, and preserve existing approved cutouts. Maintain v12 only as the matched SCAD/JSON pair.
