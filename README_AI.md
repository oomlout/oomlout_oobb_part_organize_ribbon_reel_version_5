# Rebuild the ribbon reels

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/README.md) · [Part notes](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/working.yaml) · [Resolved record](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/working.yaml) · [Populated record](parts_source/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/working.yaml)

Full ID `oobb_part_organize_ribbon_reel_core_3_diameter_50_depth`

Input | Value
---|---
`parameters.depth` | `50`
`parameters.diameter` | `3`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_organize_ribbon_reel_core_3_diameter_50_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

After editing the definition, run this in the project Python environment. A selected build can also refresh shared outputs.

~~~python
from action_make_all import main
main(filter='oobb_part_organize_ribbon_reel_core_3_diameter_50_depth')
~~~

**Check the result** — Check the core depth and the mating features on the selected ends. Verify that the ribbon clears both sides when wound. Measure the widest point of the roll. The example core is 44 mm across and leaves 50 mm between the ends.

[Layout SCAD](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/3dpr.scad) · [Layout STL](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/3dpr.stl) · [Printer project](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/working.3mf) · [Plate assignments](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Edit the eight [part definitions](config/part_details/). The four cores and drive are shared. Keep each numbered print in its original role. The two OOBB cap numbers represent two copies of the same design. Gridfinity piece 1 is the plug and piece 2 is the socket.

## Full build

Install the tools in [CAD building](CAD_BUILDING.md#ribbon-reel-release) and keep the OOBB base beside this repo. Run `python action_make_all.py` to populate the full IDs, run working_oomp and the geometry stages, check fit, publish individual prints and guides, then package and slice the 3MF projects. Use `python action_make_all.py --no-solidcraft` to omit native exports.

## Guide changes

With current production STLs and printer projects, run `python working_reel_release.py --guides-only`. This refreshes the render cache when inputs change, writes the numbered pieces, and publishes the books, navigation and catalogue pages. For new geometry run the full build. The [combined plate manifest](output/main/plates.yaml) records package and source hashes.

## Checks

Run `python -m pytest tests`. For browser checks install Playwright and Chromium. Run `python action_check_viewers.py` offline and `python action_check_viewers.py --live` after Pages deploys. Verify the [fit trials](design_stages/) physically before relying on clearance or stacking.
