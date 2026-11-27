$fn = 50;

// Print with the ribbon face on Z=0. All dimensions in millimetres.
module square_section(w, r) {
    offset(r=r, $fn=48) square([w-2*r,w-2*r],center=true);
}
module slab(w,r,z,h) {
    translate([0,0,z]) linear_extrude(h) square_section(w,r);
}
// Constant corner centres give true 45-degree flanks.
module taper(w1,r1,w2,r2,z,h) {
    hull() {
        slab(w1,r1,z,0.001);
        slab(w2,r2,z+h-0.001,0.001);
    }
}
// The feet are the standard three-stage male profile, measured from the web.
module plug_foot(web) {
    taper(41.5,3.75,37.2,1.6,web,2.15);
    slab(37.2,1.6,web+2.15,1.8);
    taper(37.2,1.6,35.6,0.8,web+3.95,0.8);
}
module cells(n) {
    for (i=[0:n-1],j=[0:n-1])
        translate([42*(i-(n-1)/2),42*(j-(n-1)/2),0]) children();
}
module socket_grid(n,web) {
    // Full female profile: 0.70 mm toe bevel, 1.80 mm upright and 2.15 mm lip.
    // Shallow wells leave 1 mm of backing under the cells.
    floor_z=web+0.8;
    top_z=floor_z+4.65;
    difference() {
        slab(n*42-0.5,3.70,0,top_z);
        cells(n) {
            slab(32,1,web,floor_z-web+0.01);
            taper(36.3,1.15,37.7,1.85,floor_z,0.7);
            slab(37.7,1.85,floor_z+0.7,1.8);
            taper(37.7,1.85,42.04,4.02,floor_z+2.5,2.17);
        }
        translate([-22.5,-22.5,web]) cube([45,45,top_z-web+0.02]);
    }
}
module gridfinity_plate(n,side,web) {
    assert(n==2 || n==3);
    assert(side=="plug" || side=="socket");
    w=n*42-0.5;
    head_z=web+(side=="plug" ? 2.25 : 0.8);
    cut=web+6;
    difference() {
        union() {
            if (side=="plug") {
                slab(w,3.75,0,web);
                cells(n) plug_foot(web);
            }
            else {
                socket_grid(n,web);
                for(a=[0:90:270]) rotate([0,0,a]) translate([15,7.5,web])
                    cylinder(d=8.8,h=head_z-web,$fn=64);
            }
        }
        translate([0,0,-0.1]) cylinder(d=17,h=cut+0.2,$fn=80);
        for(x=[-15,15],y=[-15,15]) translate([x,y,-0.1])
            cylinder(d=6.5,h=cut+0.2,$fn=64);
        // The plug is flipped for assembly. Drill only the four active stations.
        for(a=[0:90:270]) rotate([0,0,a])
            translate([15,side=="plug" ? -7.5 : 7.5,0]) {
                translate([0,0,-0.1]) cylinder(d=3.4,h=cut+0.2,$fn=48);
                translate([0,0,head_z-1.5]) cylinder(d1=3.4,d2=6.4,h=1.5,$fn=48);
                translate([0,0,head_z]) cylinder(d=6.4,h=cut,$fn=48);
            }
        j=w/2-12;
        translate([22,-0.75,-0.1]) cube([w/2-21,1.5,cut+0.2]);
        for(x=[j,w/2]) translate([x,0,-0.1]) linear_extrude(cut+0.2)
            polygon([[-2.5,0],[0,-2.5],[2.5,0],[0,2.5]]);
        translate([j-0.75,0,-0.1]) cube([1.5,min(30,w/2-12),cut+0.2]);
    }
}

// One production STL per size. The 2 mm gap keeps both prints selectable.
module gridfinity_end(n=2,web=1) {
    offset_x=(n*42-0.5+2)/2;
    translate([-offset_x,0,0]) gridfinity_plate(n,"plug",web);
    translate([ offset_x,0,0]) gridfinity_plate(n,"socket",web);
}


difference() {
	union() {
		gridfinity_end(n = 2, web = 1.0);
	}
	union();
}
