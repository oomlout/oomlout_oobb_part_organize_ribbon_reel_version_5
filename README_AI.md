# Rebuild the ribbon reels

Edit the eight [part definitions](config/part_details/). The four cores and drive are shared. Keep each numbered print in its original role. The two OOBB cap numbers represent two copies of the same design. Gridfinity piece 1 is the plug and piece 2 is the socket.

## Full build

Install the tools in [CAD building](CAD_BUILDING.md#ribbon-reel-release) and keep the OOBB base beside this repo. Run `python action_make_all.py` to populate the full IDs, run working_oomp and the geometry stages, check fit, publish individual prints and guides, then package and slice the 3MF projects. Use `python action_make_all.py --no-solidcraft` to omit native exports.

## Guide changes

With current production STLs and printer projects, run `python working_reel_release.py --guides-only`. This refreshes the render cache when inputs change, writes the numbered pieces, and publishes the books, navigation and catalogue pages. For new geometry run the full build. The [combined plate manifest](output/main/plates.yaml) records package and source hashes.

## Checks

Run `python -m pytest tests`. For browser checks install Playwright and Chromium. Run `python action_check_viewers.py` offline and `python action_check_viewers.py --live` after Pages deploys. Verify the [fit trials](design_stages/) physically before relying on clearance or stacking.
