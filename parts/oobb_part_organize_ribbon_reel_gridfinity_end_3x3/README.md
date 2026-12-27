<!-- reel-catalogue:start -->
# Gridfinity 3 × 3 end plate pair

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_organize_ribbon_reel_version_5/parts/oobb_part_organize_ribbon_reel_gridfinity_end_3x3/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

> AI-generated CAD images and instructions. Errors possible.

## Summary

The Gridfinity 3 × 3 end plate pair measures 125.5 mm square per end on a 42 mm pitch. Print with the ribbon faces down.

[Open viewer](https://oomlout.github.io/oomlout_oobb_part_organize_ribbon_reel_version_5/parts/oobb_part_organize_ribbon_reel_gridfinity_end_3x3/assembly/assembly_instructions.html) · [Download offline guide](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_organize_ribbon_reel_version_5/main/parts/oobb_part_organize_ribbon_reel_gridfinity_end_3x3/assembly/assembly_instructions.html) · [Booklet (PDF)](assembly/assembly_instructions.pdf) · [All widths (CSV)](assembly/kits.csv)

Select **one** plate in the [complete reel 3MF](working.3mf). Plates 1 to 4 give 25, 50, 75 and 100 mm of winding space respectively. Each includes two ends, one core and one drive. The standalone STL supplies only the end plate or pair.

[![Generated studio views](3dpr_presentation.png)](./)

## Details

[Printable STL](3dpr.stl) · [OpenSCAD source](3dpr.scad) · [Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/organize/ribbon/reel/gridfinity_end/3x3/)

## Parts

- [Plug end plate](part_1/) · [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · Step 2
- [Socket end plate](part_2/) · [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) · Step 3

[Part definition](../../config/part_details/oobb_part_organize_ribbon_reel_gridfinity_end_3x3/working.yaml) · [Catalogue record](working.yaml) · [Print list](pieces.json) · [Rebuild notes](README_AI.md)

<!-- oobb-print-projects:start -->
### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | Gridfinity 3x3 - 25 mm ribbon space | 4 | Print teal ends and black core and drive. Prime tower is off to fit the large plates. Add eight M3 nuts and eight M3 x 12 countersunk screws. |
| 2 | Gridfinity 3x3 - 50 mm ribbon space | 4 | Print teal ends and black core and drive. Prime tower is off to fit the large plates. Add eight M3 nuts and eight M3 x 12 countersunk screws. |
| 3 | Gridfinity 3x3 - 75 mm ribbon space | 4 | Print teal ends and black core and drive. Prime tower is off to fit the large plates. Add eight M3 nuts and eight M3 x 12 countersunk screws. |
| 4 | Gridfinity 3x3 - 100 mm ribbon space | 4 | Print teal ends and black core and drive. Prime tower is off to fit the large plates. Add eight M3 nuts and eight M3 x 12 countersunk screws. |

[Plate details (YAML)](plates.yaml)
<!-- oobb-print-projects:end -->

## Assembly

Print the [paired STL](3dpr.stl) once. The plug is on the left and the socket is on the right. The 1 mm ribbon web carries 4.75 mm plug feet or a socket with a 4.65 mm mating profile. The 5 mm diamond mouth leads into a 1.5 mm slit through the socket lip. The central 45 mm square is free of grid ribs. Four 6.5 mm bores on 30 mm centres surround the 17 mm shaft hole. Each plate takes four M3 core screws through its outward face. The socket has local screw lands and the plug heads sit 2.5 mm below the foot tips. Lift the drive off the mating faces before stacking. [Fit trials and measured checks](../../design_stages/3x3/)

Use eight [M3 hex nuts](https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/hardware_nut_m3) and eight [M3 × 12 countersunk screws](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_12_mm_length) per reel.

1. Slide four M3 hex nuts into each end of the core.

   [25 mm](../oobb_part_organize_ribbon_reel_core_3_diameter_25_depth/part_1/) · [50 mm](../oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/part_1/) · [75 mm](../oobb_part_organize_ribbon_reel_core_3_diameter_75_depth/part_1/) · [100 mm](../oobb_part_organize_ribbon_reel_core_3_diameter_100_depth/part_1/)

   [![Assembly step 1](assembly/cards/step_01.png)](assembly/cards/step_01.png)

2. Seat the first plate against the core. Tighten four M3 × 12 countersunk screws in the matching holes.

   [Plug end plate](part_1/)

   [![Assembly step 2](assembly/cards/step_02.png)](assembly/cards/step_02.png)

3. Turn the assembly over. Install the second plate with four screws. Keep both countersunk faces outward.

   [Socket end plate](part_2/)

   [![Assembly step 3](assembly/cards/step_03.png)](assembly/cards/step_03.png)

4. Slide the gear shaft into the centre. Rotate to align its four pegs and press the gear face flat.

   [Four-peg drive](../oobb_part_organize_ribbon_reel_drive_gear_3_width_3_height_6_depth/part_1/)

   [![Assembly step 4](assembly/cards/step_04.png)](assembly/cards/step_04.png)
<!-- reel-catalogue:end -->
