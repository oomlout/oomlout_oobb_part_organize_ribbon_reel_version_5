"""Release checks using local records, native print files and stored slice evidence."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import fitz
import pytest
import yaml

from working_gridfinity import ROOT, CAP, GEAR, DEPTHS, plate, core, mesh_path
from working_navigation import leaf_for
from working_pieces import kits, source_hash
from working_populate import definitions
from working_printed_pieces import digest


def test_regeneration(tmp_path, monkeypatch):
    import working_populate
    import working_oomp
    monkeypatch.chdir(tmp_path)
    records = definitions()
    working_populate.main()
    working_oomp.main(wait_for_completion=True)
    assert {p.name for p in Path("parts").iterdir()} == {x["id"] for x in records}
    for record in records:
        identity = record["id"]
        for parent in ("parts_source", "parts"):
            path = Path(parent) / identity / "working.yaml"
            actual = yaml.safe_load(path.read_bytes())
            published = yaml.safe_load((ROOT / path).read_bytes())
            if parent == "parts_source":
                assert actual == published
            else:
                for field in ("id","oobb_details","md5_6_alpha","bip_39_4_word_array","printed_pieces","core_depths"):
                    assert actual.get(field) == published.get(field)
        leaf = leaf_for(published)
        assert (leaf / "oomp_id.txt").read_text().strip() == identity
        assert digest(leaf / "3dpr.stl") == digest(mesh_path(identity))
        folder = ROOT / "parts" / identity
        rows = json.loads((folder / "pieces.json").read_bytes())
        for p, spec in zip(rows, record["printed_pieces"], strict=True):
            assert all(p[k] == v for k, v in spec.items())
            target = folder / f"part_{p['index']}"
            assert yaml.safe_load((target / "piece.yaml").read_bytes()) == p
            assert digest(target / "3dpr.stl") == p["stl_sha256"]
            assert digest(target / "3dpr.png") == p["preview_sha256"]
            assert source_hash(target / "3dpr.scad") == p["scad_sha256"]
            assert digest(mesh_path(identity)) == p["source_sha256"]
            assert p["links"]["a"].endswith(f"/{published['md5_6_alpha']}_{p['index']}")


@pytest.mark.parametrize("size", [0,2,3])
def test_guides(size):
    parent = plate(size) if size else CAP
    folder = ROOT / "parts" / parent / "assembly"
    data = json.loads((folder / "assembly_manifest.json").read_bytes())
    assert data["kits"] == kits(size=size)
    for name, sha in data["source_hashes"].items():
        assert source_hash(ROOT / name) == sha, name
    with fitz.open(folder / "assembly_instructions.pdf") as pdf:
        assert len(pdf) == 8
        links = [{link["uri"] for link in page.get_links()} for page in pdf]
    urls = {p["identity_source"] for p in data["parts"].values()}
    assert links[2] == links[3] == urls
    with (folder / "kits.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    with (folder / "parts.csv").open(encoding="utf-8-sig") as f:
        assert list(csv.DictReader(f)) == rows[:6]
    assert len(rows) == 24
    for number, width in enumerate(DEPTHS,1):
        kit = data["kits"][number-1]
        assert kit["depth_mm"] == width and kit["plate"] == number
        assert kit["prints"]["core"]["identity_source"] in links[5]
        chosen = [row for row in rows if int(row["plate"]) == number]
        assert {int(row["core_mm"]) for row in chosen} == {width}
        assert [int(row["quantity"]) for row in chosen] == [1,1,1,1,8,8]
        assert [row["identity"] for row in chosen[:4]] == [
            parent+"/part_1",parent+"/part_2",core(width)+"/part_1",GEAR+"/part_1"]
        assert [row["steps"] for row in chosen] == ["2","3","1","4","1","2,3"]
        assert all(row["direct_url"].endswith("/"+row["identity"]) for row in chosen)
    ends = data["kits"][0]["prints"]
    assert (ends["plug"]["stl_sha256"] == ends["socket"]["stl_sha256"]) == (size == 0)
    if size:
        fit = json.loads((ROOT / f"design_stages/{size}x{size}/fit_report.json").read_bytes())
        geometry = dict(pair=parent,gear=GEAR)
        geometry.update({f"core{d}":core(d) for d in DEPTHS})
        assert fit["sha256"] == {k:digest(mesh_path(v)) for k,v in geometry.items()}


def metadata(node):
    return {m.get("key"): m.get("value") for m in node.findall("metadata") if m.get("key")}


def test_3mf_contents():
    projects = [*ROOT.glob("parts/*/plates.yaml"), ROOT/"output/main/plates.yaml"]
    individual, combined = {}, {}
    for path in projects:
        data = yaml.safe_load(path.read_bytes())
        for archive, report in zip(data["files"], data["slice_validation"], strict=True):
            model = path.parent / archive["file"]
            assert digest(model) == archive["sha256"] == report["sha256"]
            with ZipFile(model) as z:
                xml = ET.fromstring(z.read("Metadata/model_settings.config"))
            objects = {o.get("id"):metadata(o) for o in xml.findall("object")}
            for entry, plate_node, sliced in zip(archive["plates"], xml.findall("plate"), report["plates"], strict=True):
                assert entry["plate"] == sliced["plate"] == int(metadata(plate_node)["plater_id"])
                assert metadata(plate_node)["plater_name"] == entry["name"]
                assert not sliced["warnings"] and sliced["gcode_bytes"] > 0
                rows = []
                for instance in plate_node.findall("model_instance"):
                    obj = objects[metadata(instance)["object_id"]]
                    rows.append(dict(name=obj["name"],filament=int(obj["extruder"])))
                assert rows == entry["objects"]
                assert len(rows) == entry["printed_pieces"] == sliced["objects"]
                assert sorted({o["filament"] for o in rows}) == sorted(sliced["filament_slots"])
                for stl, sha in zip(entry["source_stls"],entry["source_sha256"],strict=True):
                    assert digest(ROOT/stl) == sha
                if len(rows) == 4:
                    depth = int(rows[2]["name"].split()[0])
                    identity = entry["part_id"]
                    assert [Path(x).parent.name for x in entry["source_stls"]] == [identity,core(depth),GEAR]
                    target = combined if path == projects[-1] else individual
                    if target is individual:
                        assert DEPTHS[entry["plate"]-1] == depth
                    target[identity,depth] = rows
                else:
                    assert len(rows) == 1 and path != projects[-1]
    assert len(projects) == 9 and len(combined) == 12 and combined == individual


def test_local_links():
    docs = [ROOT/"README.md",ROOT/"README_AI.md",ROOT/"output/main/README.md"]
    docs.extend((ROOT/"parts").rglob("README*.md"))
    docs.extend((ROOT/"navigation_oobb").rglob("README.md"))
    for doc in docs:
        for href in re.findall(r'(?:\]\(|(?:src|href)=")([^)"]+)',doc.read_text(encoding="utf-8")):
            if not href.startswith(("http:", "https:")):
                assert (doc.parent / unquote(href.split("#")[0])).exists(), (doc,href)
