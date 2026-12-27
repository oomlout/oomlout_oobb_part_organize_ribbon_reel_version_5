"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_organize_ribbon_reel_core_3_diameter_50_depth"


def arrange(**kwargs):
    bench(251)
    end=PART.parent/"oobb_part_organize_ribbon_reel_end_cap_7_width_7_height_3_depth"
    for z in (0,53):mesh(end/"3dpr.stl",pos=(0,0,z),seat=True)
    mesh(PART/"3dpr.stl","black",(0,0,3))
    disc("Ribbon winding","wire",(0,0,28),42,48,bevel=.45)
    for i in range(4):
        disc("Woven stripe","white",(0,0,9+12*i),42.1,1)
    box("Free end","wire",(55,-41.85,28),(110,.45,48),.14)
    for i in range(4):box("Stripe","white",(55,-42.1,9+12*i),(110,.1,1))
    camera(251,(13,0,27),(.8,-1.65,.81))
