import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 7

    https://adventofcode.com/2026/day/7
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Imports
    """)
    return


@app.cell
def _():
    import marimo as mo

    from aoc.utils import read_data

    return mo, read_data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Day 7
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.function
def exercise_07_1_locate_target(
    location_instructions: list[str],
    target: str,
) -> tuple[int, int]:
    """Find the location of a target by resolving the location instructions.

    There are three kinds of instructions:
    - "A is at 10606,13707" gives a location directly.
    - "B is +17,-161 from A" places B at an offset from A.
    - "D is between E and B" places D halfway between E and B, with the fraction
      dropped.

    The "is at" locations are read first. Then the other instructions are passed
    over again and again, and each pass resolves every instruction whose
    reference locations are already known. This stops when a pass resolves
    nothing new.

    Args:
        location_instructions (list[str]): The instructions, one per line.
        target (str): The name of the location to find, such as "SHOVEL".

    Returns:
        target_location (tuple[int, int]): The x and y coordinates of the
            target.
    """
    all_locations: dict[str, tuple[int, int]] = {}

    for instruction_line in location_instructions:
        if "is at" in instruction_line:
            si = instruction_line.split()  # 'si' short for 'separated instruction'.
            coordinates = si[-1].split(",")
            all_locations[si[0]] = (int(coordinates[0]), int(coordinates[1]))

    while True:
        added_per_iteration = []

        for instruction_line in location_instructions:
            if "from" in instruction_line:
                si = instruction_line.split()
                if si[0] not in all_locations and si[-1] in all_locations:
                    offset = [int(c) for c in si[2].split(",")]
                    coordinates = (
                        all_locations[si[-1]][0] + offset[0],
                        all_locations[si[-1]][1] + offset[1],
                    )
                    all_locations[si[0]] = coordinates
                    added_per_iteration.append(si[0])
            elif "is between" in instruction_line:
                si = instruction_line.split()
                if si[0] not in all_locations and (
                    si[3] in all_locations and si[5] in all_locations
                ):
                    coordinates = (
                        int((all_locations[si[3]][0] + all_locations[si[5]][0]) / 2),
                        int((all_locations[si[3]][1] + all_locations[si[5]][1]) / 2),
                    )
                    all_locations[si[0]] = coordinates
                    added_per_iteration.append(si[0])

        if not added_per_iteration:
            break

    target_location = all_locations[target]

    return target_location


@app.cell
def _():
    example_location_instructions: list[str] = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]

    target = "SHOVEL"

    example_shovel_location = exercise_07_1_locate_target(
        location_instructions=example_location_instructions, target=target
    )

    assert example_shovel_location == (10185, 13797)
    return (target,)


@app.cell
def _(read_data, target):
    location_instructions: list[str] = read_data(
        file_path="data/2026/2026_day_07.txt", separator="\n"
    )

    shovel_location = exercise_07_1_locate_target(
        location_instructions=location_instructions,
        target=target,
    )

    assert shovel_location == (13456, 19556)
    return (location_instructions,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.function
def exercise_07_2_locate_target(
    location_instructions: list[str],
    target: str,
) -> tuple[int, int]:
    """Find the location of a target by resolving the location instructions.

    There are three kinds of instructions:
    - "A is at 10606,13707" gives a location directly.
    - "B is +17,-161 from A" places B at an offset from A.
    - "D is between E and B" places D halfway between E and B, with the fraction
      dropped.

    The "is at" locations are read first. Then the other instructions are passed
    over again and again, and each pass resolves every instruction whose
    reference locations are already known. This stops when a pass resolves
    nothing new.

    Args:
        location_instructions (list[str]): The instructions, one per line.
        target (str): The name of the location to find, such as "SHOVEL".

    Returns:
        target_location (tuple[int, int]): The x and y coordinates of the
            target.
    """
    all_locations: dict[str, tuple[int, int]] = {}

    for instruction_line in location_instructions:
        if "is at" in instruction_line:
            si = instruction_line.split()  # 'si' short for 'separated instruction'.
            coordinates = si[-1].split(",")
            all_locations[si[0]] = (int(coordinates[0]), int(coordinates[1]))

    while True:
        added_per_iteration = []

        for instruction_line in location_instructions:
            if "from" in instruction_line:
                si = instruction_line.split()
                if si[0] not in all_locations and si[-1] in all_locations:
                    offset = [int(c) for c in si[2].split(",")]
                    coordinates = (
                        all_locations[si[-1]][0] + offset[0],
                        all_locations[si[-1]][1] + offset[1],
                    )
                    all_locations[si[0]] = coordinates
                    added_per_iteration.append(si[0])
            elif "is between" in instruction_line:
                si = instruction_line.split()
                if si[0] not in all_locations and (
                    si[3] in all_locations and si[5] in all_locations
                ):
                    coordinates = (
                        int((all_locations[si[3]][0] + all_locations[si[5]][0]) / 2),
                        int((all_locations[si[3]][1] + all_locations[si[5]][1]) / 2),
                    )
                    all_locations[si[0]] = coordinates
                    added_per_iteration.append(si[0])

        if not added_per_iteration:
            break

    in_between_chains = []
    
    for instruction_line in location_instructions:
        if "is between" in instruction_line:
            si = instruction_line.split()
            if si[0] not in all_locations:
                current_chain = [si[3], si[0], si[5]]
                # print(current_chain)
                for i, chain in enumerate(in_between_chains):
                    if si[3] in chain:
                        test = [x for x in chain if x in all_locations]
                        if test:
                            print(si[3], current_chain, chain)
                            print([x for x in chain if x in all_locations])
                            print([x for x in current_chain if x in all_locations])

                            print()
                        break
                    elif si[5] in chain:
                        break
                in_between_chains.append(current_chain)

    # for x in in_between_chains:
    #     print(x)
            
                

    # target_location = all_locations[target]

    return (0, 0)


@app.cell
def _(location_instructions: list[str]):
    second_target = "X"

    location_barrel_of_quantum_uncertainty = exercise_07_2_locate_target(
        location_instructions=location_instructions,
        target=second_target,
    )

    print(location_barrel_of_quantum_uncertainty)

    # assert shovel_location == [13456, 19556]
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    # # - Code from part 1 does not extend to part 2
    # # - It could be because of this scenario. You have nodes A and D, for
    # # which you already know the location. Then it could happen that B is
    # # defined as in between A and C. And C is defined as in between B and D.
    # # For that scenario, the code doesnt detect it yet. There could even be
    # # longer of these 'in between' chains.
    # # - I can't currently think of any other scenario that may occur in the
    # # data that we are not detecting yet.

    # def exercise_07_2_locate_target(
    #     location_instructions: list[str],
    #     target: str,
    # ) -> tuple[int, int]:
    #     """ """
    #     all_locations: dict[str, tuple[int, int]] = {}

    #     processed_instructions: list[str] = []
    #     print(f"{len(processed_instructions)=}")

    #     for instruction_line in location_instructions:
    #         if "is at" in instruction_line:
    #             processed_instructions.append(instruction_line)
    #             si = instruction_line.split()  # 'si' short for 'separated instruction'.
    #             coordinates = si[-1].split(",")
    #             all_locations[si[0]] = [int(coordinates[0]), int(coordinates[1])]

    #     remaining_intructions: list[str] = [
    #         il for il in location_instructions if il not in processed_instructions
    #     ]
    #     print(f"{len(processed_instructions)=} {len(remaining_intructions)=}")

    #     counter = 0
    #     while True:
    #         added_per_iteration = []

    #         for instruction_line in location_instructions:
    #             if "from" in instruction_line:
    #                 si = instruction_line.split()
    #                 if si[0] not in all_locations and si[-1] in all_locations:
    #                     processed_instructions.append(instruction_line)
    #                     offset = [int(c) for c in si[2].split(",")]
    #                     coordinates = [
    #                         all_locations[si[-1]][0] + offset[0],
    #                         all_locations[si[-1]][1] + offset[1],
    #                     ]
    #                     all_locations[si[0]] = coordinates
    #                     added_per_iteration.append(si[0])
    #             elif "is between" in instruction_line:
    #                 si = instruction_line.split()
    #                 if si[0] not in all_locations and (
    #                     si[3] in all_locations and si[5] in all_locations
    #                 ):
    #                     processed_instructions.append(instruction_line)
    #                     coordinates = [
    #                         int((all_locations[si[3]][0] + all_locations[si[5]][0]) / 2),
    #                         int((all_locations[si[3]][1] + all_locations[si[5]][1]) / 2),
    #                     ]
    #                     all_locations[si[0]] = coordinates
    #                     added_per_iteration.append(si[0])

    #         remaining_intructions: list[str] = [
    #             il for il in location_instructions if il not in processed_instructions
    #         ]
    #         print(f"{counter} {len(processed_instructions)=} {len(remaining_intructions)=}")
    #         counter += 1

    #         if not added_per_iteration:
    #             break

    #     unique_nodes = set()
    #     for instruction_line in remaining_intructions:
    #         si = instruction_line.split()
    #         if "is at" in instruction_line:
    #             unique_nodes.add(si[0])
    #         elif "from" in instruction_line:
    #             unique_nodes.add(si[0])
    #             unique_nodes.add(si[-1])
    #         elif "is between" in instruction_line:
    #             unique_nodes.add(si[0])
    #             unique_nodes.add(si[3])
    #             unique_nodes.add(si[5])
    #         else:
    #             print(instruction_line)

    #     print(f"{len(unique_nodes)=}")

    #     for x in unique_nodes:
    #         if x in all_locations:
    #             print(x, "found")
    #         else:
    #             print(x)

    #     # target_location = all_locations[target]

    #     return (0, 0)
    return


@app.cell
def _():
    # second_target = "X"

    # location_barrel_of_quantum_uncertainty = exercise_07_2_locate_target(
    #     location_instructions=location_instructions,
    #     target=second_target,
    # )

    # print(location_barrel_of_quantum_uncertainty)

    # # assert shovel_location == [13456, 19556]
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
