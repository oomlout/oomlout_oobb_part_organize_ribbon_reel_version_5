"""Publish reel instructions, fit trials, catalogue pages and MakerWorld project files."""
import json
import yaml

from working_gridfinity import CAP, GEAR, ROOT, STEPS, DEPTHS, core
from working_navigation import leaf_for, main as navigation, relative
from working_reel_presentation import LABELS, NOTICE, URL, family, version_folder


def write_generated(path, body):
    start,end = "<!-- reel-catalogue:start -->","<!-- reel-catalogue:end -->"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    block = start+"\n"+body.strip()+"\n"+end
    if start in old and end in old:
        old = old[:old.index(start)]+block+old[old.index(end)+len(end):]
    else:
        old = old.rstrip()+"\n\n"+block
    path.write_text(old.strip()+"\n",encoding="utf-8")


def readmes():
    discovery = navigation()
    rows = []
    index = {}
    cores = " · ".join(f"[{d} mm](../{core(d)}/part_1/)" for d in DEPTHS)
    for n in (0,2,3):
        folder = version_folder(n)
        link = relative(ROOT,folder)
        name = family(n)
        guide = "assembly/assembly_instructions"
        manifest = json.loads((folder/"assembly/assembly_manifest.json").read_bytes())
        parts = manifest["parts"]
        hardware = (f"Use eight [M3 hex nuts]({parts['nut']['identity_source']}) and "
                    f"eight [M3 × 12 countersunk screws]({parts['screw']['identity_source']}) per reel.")
        hosted = manifest["book"]["viewer_url"]
        offline = URL.replace("github.com","raw.githubusercontent.com")+f"/main/{link}/{guide}.html"
        rows.append(f"| [![{name} reel]({link}/assembly/thumbnail.png)]({link}/) | [{name}]({link}/) | {n*42-.5 if n else 104:g} mm square | [4-plate kit]({link}/working.3mf) | [Viewer]({hosted}) · [Offline HTML]({offline}) | [PDF]({link}/{guide}.pdf) · [CSV]({link}/assembly/kits.csv) |")
        from PIL import Image
        im = Image.open(folder/"assembly/render/raw/book_cover.png").convert("RGBA")
        im.thumbnail((240,240))
        canvas = Image.new("RGB",im.size,"#f6f4ef")
        canvas.paste(im,mask=im.getchannel("A"))
        canvas.save(folder/"assembly/thumbnail.png")
        sequence = []
        links = [cores, f"[{parts['plug']['name']}](part_1/)", f"[{parts['socket']['name']}](part_2/)",
                 f"[Four-peg drive](../{GEAR}/part_1/)"]
        for i,(action,ref) in enumerate(zip(STEPS,links,strict=True),1):
            sequence.append(f"{i}. {action}\n\n   {ref}\n\n   [![Assembly step {i}](assembly/cards/step_{i:02d}.png)](assembly/cards/step_{i:02d}.png)")
        fit = "Print the [cap STL](3dpr.stl) twice. Both caps are identical. Install the countersinks facing out."
        if n:
            fit = (f"Print the [paired STL](3dpr.stl) once. The plug is on the left and the socket is on the right. "
                   f"The 1 mm ribbon web carries 4.75 mm plug feet or a socket with a 4.65 mm mating profile. The 5 mm diamond mouth leads into a 1.5 mm slit through the socket lip. "
                   f"The central 45 mm square is free of grid ribs. Four 6.5 mm bores on 30 mm centres surround the 17 mm shaft hole. Each plate takes four M3 core screws through its outward face. The socket has local screw lands and the plug heads sit 2.5 mm below the foot tips. Lift the drive off the mating faces before stacking. "
                   f"[Fit trials and measured checks](../../design_stages/{n}x{n}/)")
        guides = (f"[Open viewer]({hosted}) · [Download offline guide]({offline}) · [Booklet (PDF)]({guide}.pdf) · "
                  "[All widths (CSV)](assembly/kits.csv)")
        index[folder.name] = (guides, fit+"\n\n"+hardware+"\n\n"+"\n\n".join(sequence))
    for identifier,label in LABELS.items():
        folder = ROOT/"parts"/identifier
        data = yaml.safe_load((folder/"working.yaml").read_text(encoding="utf-8"))
        cfg = data.get("oobb_details",{})
        n = cfg.get("cells")
        if n:
            description = f"The {label} measures {n*42-.5:g} mm square per end on a 42 mm pitch. Print with the ribbon faces down."
        elif identifier == GEAR:
            description = "A removable drive with a 44 mm face, a 15 mm shaft and four tapered locating pegs."
        elif identifier == CAP:
            description = "The original 104 mm square OOBB end plate. Two identical prints close a reel."
        else:
            description = f"A 44 mm diameter winding drum with {cfg['depth']} mm between end plates. Print upright."
        if identifier in index:
            guides, assembly = index[identifier]
            print_note = ("Select **one** plate in the [complete reel 3MF](working.3mf). Plates 1 to 4 give 25, 50, 75 and 100 mm of winding space respectively. "
                          "Each includes two ends, one core and one drive. The standalone STL supplies only the end plate or pair.")
        else:
            guides = " · ".join(f"[{family(size)} guide](../{version_folder(size).name}/#assembly)" for size in (0,2,3))
            assembly = "Use this part with any of the three reel families. " + guides
            print_note = "The [single-part 3MF](working.3mf) prints this replacement only. For a complete reel, [choose an end family](../../README.md#assembly)."
        pieces = json.loads((folder/"pieces.json").read_bytes())
        downloads = "\n".join(f"- [{p['name']}]({p['folder']}/) · [STL]({p['folder']}/3dpr.stl) · [SCAD]({p['folder']}/3dpr.scad) · Step {p['step']}" for p in pieces)
        text = f"""# {label}

> {NOTICE}

## Summary

{description}

{guides}

{print_note}

[![Generated studio views](3dpr_presentation.png)](./)

## Details

[Printable STL](3dpr.stl) · [OpenSCAD source](3dpr.scad) · [Part folder](./) · [OOBB navigation]({relative(folder,leaf_for(data))}/)

## Parts

{downloads}

[Part definition](../../config/part_details/{identifier}/working.yaml) · [Catalogue record](working.yaml) · [Print list](pieces.json) · [Rebuild notes](README_AI.md)

## Assembly

{assembly}
"""
        write_generated(folder/"README.md",text)
        notes = [f"# {label}", "", f"Edit the [definition](../../config/part_details/{identifier}/working.yaml). Keep the piece numbers stable.",
                 "", "Compare [materialised data](working.yaml), [individual prints](pieces.json) and the [plate manifest](plates.yaml)."]
        if identifier in index:
            notes.extend(["", "Compare the [four-width inventory](assembly/kits.csv) with the [guide manifest](assembly/assembly_manifest.json). The 25 mm kit appears in the illustrations."])
        notes.extend(["", "See the [rebuild commands](../../README_AI.md).", ""])
        (folder/"README_AI.md").write_text("\n".join(notes),encoding="utf-8")
    title = """# OOBB ribbon reels

Print a reel for ribbon up to 25, 50, 75 or 100 mm wide. The original end plates use the OOBB hole grid. The two Gridfinity versions sit in a baseplate and let one reel stack on another. All three use the same winding cores and removable four-peg drive.

Based on [oomlout’s OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) and [Zack Freedman’s Gridfinity](https://www.youtube.com/watch?v=ra_9zU-mnl8), using [willtree8’s dimension reference](https://gridfinity.xyz/specification/).

> This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

AI-generated CAD images and instructions. Errors possible. Physical fit has yet to be confirmed on a print.

## Print and fit

[Download the named Bambu Studio plates](output/main/) or [print a small interface trial](design_stages/). Each plate in the collection makes one complete reel with a removable drive. The core length is the distance between the two ribbon faces. Leave enough clearance for the ribbon to turn freely.

For individual files, print the original OOBB cap twice or print a Gridfinity pair once. Add one core and one drive. Each Gridfinity folder also has separate plug and socket downloads for repairs. Print the flat ribbon faces on the bed. Remove the drive from the mating faces before stacking.

"""
    intro = ("Select **one plate** in a family 3MF. Plates 1, 2, 3 and 4 correspond to 25, 50, 75 and 100 mm cores. "
             "Each guide illustrates the 25 mm core. Page 6 links to every width. Filter the CSV by core width for one kit.")
    write_generated(ROOT/"README.md",title+f"[Browse printable parts]({relative(ROOT,discovery)}/) · [Rebuild the files](README_AI.md)\n\n## Assembly\n\n{intro}\n\n{hardware}\n\n| Reel | Version | Footprint | Complete reel | Assembly | Files |\n| --- | --- | --- | --- | --- | --- |\n"+"\n".join(rows))

    main_index = ROOT / "output/main/plates.yaml"
    if main_index.is_file():
        import sys
        sys.path.insert(0, str(ROOT / "components/print_profiles"))
        from print_project_readmes import update_print_links
        update_print_links(ROOT, [*ROOT.glob("parts/*/plates.yaml"), main_index])


def main(**kwargs):
    guides_only = kwargs.get("guides_only", False)
    import working_fit
    import working_reel_presentation
    import working_3mf
    if not guides_only:
        working_fit.main()
    working_reel_presentation.main()
    readmes()
    if not guides_only:
        working_3mf.main(slice_profiles=True)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--guides-only", action="store_true")
    main(**vars(parser.parse_args()))

