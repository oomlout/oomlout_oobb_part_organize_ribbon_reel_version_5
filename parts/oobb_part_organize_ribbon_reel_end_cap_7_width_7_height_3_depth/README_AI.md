# OOBB end cap

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth`

Input | Value
---|---
`parameters.depth` | `3`
`parameters.height` | `7`
`parameters.width` | `7`
`core_depths` | `[25, 50, 75, 100]`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

After editing the definition, run this in the project Python environment. A selected build can also refresh shared outputs.

~~~python
from action_make_all import main
main(filter='oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth')
~~~

**Check the result** — Check the core depth and the mating features on the selected ends. Verify that the ribbon clears both sides when wound.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 2 indexed pieces](part_1/)
<!-- workshop:end -->

Edit the [definition](../../config/part_details/oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth/working.yaml). Keep the piece numbers stable.

Compare [materialised data](working.yaml), [individual prints](pieces.json) and the [plate manifest](plates.yaml).

Compare the [four-width inventory](assembly/kits.csv) with the [guide manifest](assembly/assembly_manifest.json). The 25 mm kit appears in the illustrations.

See the [rebuild commands](../../README_AI.md).
