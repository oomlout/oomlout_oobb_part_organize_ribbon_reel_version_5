module pair() { import("../../parts/oobb_part_organize_ribbon_reel_gridfinity_end_3x3/3dpr.stl"); }
module gear() { import("../../parts/oobb_part_organize_ribbon_reel_drive_gear_3_width_3_height_6_depth/3dpr.stl"); }
module core25() { import("../../parts/oobb_part_organize_ribbon_reel_core_3_diameter_25_depth/3dpr.stl"); }
module core50() { import("../../parts/oobb_part_organize_ribbon_reel_core_3_diameter_50_depth/3dpr.stl"); }
module core75() { import("../../parts/oobb_part_organize_ribbon_reel_core_3_diameter_75_depth/3dpr.stl"); }
module core100() { import("../../parts/oobb_part_organize_ribbon_reel_core_3_diameter_100_depth/3dpr.stl"); }
module plug() { intersection() { translate([63.75,0,0]) pair(); translate([-63,-63,-1]) cube([126,126,10]); } }

module socket() { intersection() { translate([-63.75,0,0]) pair(); translate([-63,-63,-1]) cube([126,126,10]); } }
