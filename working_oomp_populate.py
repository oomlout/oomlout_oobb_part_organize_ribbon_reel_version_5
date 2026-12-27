import copy

from oomp_populate_helper import build_oomp_id, write_extras


def main(**kwargs):
    from working_populate import definitions
    options = []
    for record in definitions(**kwargs):
        option = dict(record["parameters"])
        if option["oobb_type"] == "end_cap" and option["width"] != option["height"]:
            raise ValueError("End caps must be square")
        taxonomy = ["oobb", "part", "organize", "ribbon", "reel", option["oobb_type"]]
        if option["oobb_type"] == "gridfinity_end":
            taxonomy.append(f'{option["cells"]}x{option["cells"]}')
        elif option["oobb_type"] == "core":
            taxonomy.extend([f'{option["diameter"]}_diameter', f'{option["depth"]}_depth'])
        else:
            taxonomy.extend([f'{option["width"]}_width', f'{option["height"]}_height', f'{option["depth"]}_depth'])
        for index, value in enumerate(taxonomy, 1):
            option[f"taxonomy_{index}"] = value
        option["oobb_details"] = copy.deepcopy(option)
        option["oobb_details"].update(run_scad=True, run_solidcraft=False)

        if build_oomp_id(option) != record["id"]:
            raise ValueError(f"Parameters no longer match {record['id']}")
        option["printed_pieces"] = record["printed_pieces"]
        if "core_depths" in record:
            option["core_depths"] = record["core_depths"]
        options.append(option)

    import working_oomp_populate_extra_detail
    working_oomp_populate_extra_detail.main(extras=options)
    write_extras(options)


if __name__ == "__main__":
    main()
