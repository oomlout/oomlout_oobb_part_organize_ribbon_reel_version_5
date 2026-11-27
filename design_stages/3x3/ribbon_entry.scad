use <models.scad>;

union() {
    intersection() {
        socket();
        translate([52.75,-6,-1]) cube([10.1,12,8.45]);
    }
    translate([52.75,-1,0]) cube([2,2,1.0]);
}
