"""Catalogue definitions shared by population, fit fixtures and publication."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREFIX = "oobb_part_organize_ribbon_reel_"
DEPTHS = (25, 50, 75, 100)
WEB = 1.0
FOOT = 4.75
SOCKET_DEPTH = 4.65
SOCKET_FLOOR = WEB + 0.8
RIM = SOCKET_FLOOR - WEB + SOCKET_DEPTH
STACK_SPACING = SOCKET_FLOOR + WEB + FOOT
HEAD_PLANE = {"plug": WEB+2.25, "socket": SOCKET_FLOOR}
GEAR_FACE = {"plug": WEB+FOOT, "socket": SOCKET_FLOOR}
GEAR_THICKNESS = 6
GEAR = PREFIX + "drive_gear_3_width_3_height_6_depth"
CAP = PREFIX + "end_cap_7_width_7_height_3_depth"
BASE = ROOT.parent / "oomlout_oobb_version_5"
STEPS = (
    "Slide four M3 hex nuts into each end of the core.",
    "Seat the first plate against the core. Tighten four M3 × 12 countersunk screws in the matching holes.",
    "Turn the assembly over. Install the second plate with four screws. Keep both countersunk faces outward.",
    "Slide the gear shaft into the centre. Rotate to align its four pegs and press the gear face flat.",
)


def core(depth):
    return PREFIX + f"core_3_diameter_{depth}_depth"


def plate(n):
    return PREFIX + f"gridfinity_end_{n}x{n}"


def pair_offset(n):
    return (n * 42 - 0.5 + 2) / 2


def plate_meshes(n):
    """Extract the plug (left) and socket (right), centred for assembly."""
    import numpy as np
    import trimesh

    pair = trimesh.load_mesh(mesh_path(plate(n)))
    bodies = sorted(pair.split(only_watertight=False), key=lambda body: body.bounds[0, 0])
    if len(bodies) != 2 or not all(body.is_volume for body in bodies):
        raise ValueError(f"{plate(n)} must contain two closed bodies")

    plug, socket = bodies
    for body, shift in ((plug, pair_offset(n)), (socket, -pair_offset(n))):
        body.apply_translation((shift, 0, 0))
        centre = body.bounds.mean(axis=0)[:2]
        if not np.allclose(centre, 0, atol=0.0001):
            raise ValueError(f"Unexpected body placement in {plate(n)}")
    return {"plug": plug, "socket": socket}


def definitions():
    from working_populate import definitions as records
    options = []
    for record in records():
        if record["parameters"]["oobb_type"] == "gridfinity_end":
            options.append(record["parameters"])
    return options


def parts_for(n, depth):
    end = plate(n) if n else CAP
    return [end, end, core(depth), GEAR]


def mesh_path(part_id):
    return ROOT / "parts" / part_id / "3dpr.stl"

