"""Publish the reviewed project-summary BOM in the main and per-design formats."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from print_project_readmes import update_print_links
from project_summary import SummaryPlate
from working_gridfinity import GEAR, DEPTHS, core, mesh_path
import trimesh
from working_project_summary import build_plates


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = [plate for plate in build_plates() if kwargs["filter"] in plate.part_id]
    indexes = []
    if plates:
        indexes = publish_print_projects(
            plates=plates, template=ROOT / "source_file/print_profiles/default.3mf",
            repo_root=ROOT, title="OOBB ribbon reels", full_catalogue=not kwargs["filter"],
        )
    singletons = []
    for identity in [GEAR, *(core(depth) for depth in DEPTHS)]:
        if kwargs["filter"] not in identity:
            continue
        source = mesh_path(identity)
        mesh = trimesh.load_mesh(source)
        label = "Drive gear" if identity == GEAR else f"{identity.rsplit('_', 2)[-2]} mm winding core"
        singletons.append(SummaryPlate(part_id=identity, name=label, pieces=[(label, mesh)],
            source_stls=[source.relative_to(ROOT).as_posix()], filaments=[4], notes="Print one piece in black PLA."))
    if singletons:
        indexes += publish_print_projects(plates=singletons, template=ROOT / "source_file/print_profiles/default.3mf",
            repo_root=ROOT, title="OOBB ribbon reel parts", full_catalogue=False)
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    update_print_links(ROOT, indexes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
