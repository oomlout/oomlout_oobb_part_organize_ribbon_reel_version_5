"""Load the editable part records and materialise the OOMP catalogue."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
DIRECTORY = ROOT / "config/part_details"


def definitions(**kwargs):
    directory = Path(kwargs.get("directory", DIRECTORY))
    match = kwargs.get("part_filter", "") or kwargs.get("filter", "")
    records = []
    for path in sorted(directory.glob("*/working.yaml")):
        if match and match not in path.parent.name:
            continue
        record = yaml.safe_load(path.read_bytes())
        if record["id"] != path.parent.name:
            raise ValueError(f"Definition in wrong folder: {path}")
        kind = record["parameters"]["oobb_type"]
        roles = {"core": ("core",), "drive_gear": ("gear",),
                 "end_cap": ("plug", "socket"), "gridfinity_end": ("plug", "socket")}[kind]
        pieces = record["printed_pieces"]
        for i, (p, role) in enumerate(zip(pieces, roles, strict=True), 1):
            if (p["index"], p["role"], p["step"]) != (i, role, ("core", "plug", "socket", "gear").index(role)+1):
                raise ValueError(f"Review piece number, role and assembly step in {path}")
        records.append(record)
    if not records and not match:
        raise ValueError(f"No reel definitions under {directory}")
    return records


def main(**kwargs):
    from working_oomp_populate import main as populate
    return populate(**kwargs)


if __name__ == "__main__":
    main()
