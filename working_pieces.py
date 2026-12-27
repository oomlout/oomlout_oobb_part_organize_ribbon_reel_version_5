"""Individual print files and complete four-print reel selections."""
import hashlib
import json
import shutil
from pathlib import Path

import trimesh
import yaml

import working_printed_pieces as printed
from working_populate import definitions
from working_gridfinity import ROOT, CAP, GEAR, DEPTHS, plate, plate_meshes, parts_for

URL = "https://github.com/oomlout/oomlout_oobb_part_organize_ribbon_reel_version_5"


def source_hash(path):
    raw = path.read_bytes()
    if path.suffix in (".yaml", ".py", ".scad", ".svg", ".txt", ".json", ".html"):
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def publish_part(**kwargs):
    record = kwargs["record"]
    folder = ROOT / "parts" / record["id"]
    for parent in ("parts_source", "parts"):
        material = yaml.safe_load((ROOT / parent / folder.name / "working.yaml").read_bytes())
        for key in ("printed_pieces", "core_depths"):
            if material.get(key) != record.get(key):
                raise ValueError(f"Repopulate {folder.name} before changing {key}")
        if any(material["oobb_details"][k] != v for k, v in record["parameters"].items()):
            raise ValueError(f"Stale parameters in {folder.name}")
    settings = record["parameters"]
    size = settings.get("cells")
    pair = plate_meshes(size) if size else None
    stl = folder / "3dpr.stl"
    rows = printed.describe(folder, record["printed_pieces"])
    for row in rows:
        leaf = folder / row["folder"]
        leaf.mkdir(exist_ok=True)
        if size:
            role = row["role"]
            pair[role].export(leaf / "3dpr.stl")
            modules = (ROOT / "source_file/gridfinity_end.scad").read_text(encoding="utf-8")
            source = f'$fn = 50;\n{modules}\ngridfinity_plate({size}, "{role}", {settings["web"]});\n'
            (leaf / "3dpr.scad").write_text(source, encoding="utf-8", newline="\n")
            preview = folder / "assembly/render/raw" / f"part_{role}.png"
            usage = "Use one plug and one socket per reel. The parent STL already contains both."
        else:
            for suffix in ("stl", "scad"):
                shutil.copyfile(folder / f"3dpr.{suffix}", leaf / f"3dpr.{suffix}")
            preview = ROOT / "build/reel_presentation" / folder.name / "angle.png"
            usage = ("Print two identical caps per reel. This file contains one cap." if folder.name == CAP
                     else "Use one removable drive per reel." if folder.name == GEAR
                     else "Choose one core width per reel. Leave room for the ribbon to turn freely.")
        shutil.copyfile(preview, leaf / "3dpr.png")
        mesh = trimesh.load_mesh(leaf / "3dpr.stl")
        if not mesh.is_volume or mesh.body_count != 1 or abs(mesh.bounds[0, 2]) > .001:
            raise ValueError(f"Invalid piece: {leaf}")
        row.update(usage=usage, source_sha256=printed.digest(stl), stl_sha256=printed.digest(leaf / "3dpr.stl"),
                   scad_sha256=source_hash(leaf / "3dpr.scad"), preview_sha256=printed.digest(leaf / "3dpr.png"))
        (leaf / "piece.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True),
                                         encoding="utf-8", newline="\n")
    printed.write_exports(folder, rows)


def kits(**kwargs):
    size = kwargs["size"]
    end = plate(size) if size else CAP
    parent = ROOT / "parts" / end
    depths = yaml.safe_load((parent / "working.yaml").read_bytes())["core_depths"]
    if tuple(depths) != DEPTHS:
        raise ValueError(f"Plate order does not match the selectable widths for {end}")
    result = []
    for number, depth in enumerate(depths, 1):
        parts = {}
        for identity, suffix in zip(parts_for(size, depth), (1, 2, 1, 1), strict=True):
            folder = ROOT / "parts" / identity
            row = json.loads((folder / "pieces.json").read_bytes())[suffix - 1]
            if row["parent"] != identity or row["index"] != suffix:
                raise ValueError(f"Unexpected print identity for {identity}")
            item = printed.book_part(row, URL)
            item.update(step=row["step"], stl_sha256=row["stl_sha256"])
            parts[row["role"]] = item
        if list(parts) != ["plug", "socket", "core", "gear"]:
            raise ValueError(f"Wrong set of prints for {end}")
        result.append(dict(plate=number, depth_mm=depth, prints=parts))
    return result


def main(**kwargs):
    kwargs.setdefault("part_filter", "")
    for record in definitions(**kwargs):
        publish_part(record=record)


if __name__ == "__main__":
    main()
