use <models.scad>;

// Two 25 mm reels with the removable drives lifted off for stacking.
color("teal") {
    translate([0,0,-25]) rotate([180,0,0]) plug();
    socket();
    translate([0,0,7.55]) rotate([180,0,0]) plug();
    translate([0,0,32.55]) socket();
}
color("dimgray") {
    translate([0,0,-25]) core25();
    translate([0,0,7.55]) core25();
}
