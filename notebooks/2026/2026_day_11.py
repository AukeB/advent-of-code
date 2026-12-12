import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 11

    https://adventofcode.com/2026/day/11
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
    ## Day 11
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.function
def exercise_11_1_find_location_id(
    logistics_software: list[str],
    item_number: int
) -> int:
    """Run the warehouse logistics software to find where an item is stored.

    The only computer old enough to run the software got coffee spilled on it,
    so this function runs the backup copy instead. The computer has a single
    register, the accumulator (acc), which starts at the item number. Each
    instruction, run from top to bottom, updates acc in one of two ways:
    - "acc = acc + X" adds X to acc.
    - "acc = X - acc" subtracts acc from X.

    An instruction can end with one condition, "if acc < Y" or "if acc > Y". The
    instruction then only runs when acc is strictly less than or greater than Y,
    and is skipped otherwise.

    Args:
        logistics_software (list[str]): The backup copy of the software, one
            instruction per line.
        item_number (int): The number of the item to locate, such as 2026 for
            the official North Pole hard copy of pi.

    Returns:
        acc (int): The value of the accumulator after the last instruction,
            which is the ID of the location where the item is stored.
    """
    acc = item_number
    
    for instruction_line in logistics_software:
        il = instruction_line.split(" ")
        
        if len(il) > 5:
            if il[7] == ">" and acc <= int(il[8]):
                continue
            elif il[7] == "<" and acc >= int(il[8]):
                continue            

        if il[2].lstrip("-").isdigit():
            acc = int(il[2]) - acc
        else:
            acc = acc + int(il[4])

    return acc


@app.cell
def _():
    example_logistics_software: list[str] = [
        "acc = acc + 48 if acc < 460",
        "acc = 1538 - acc",
        "acc = 2109 - acc if acc > 1055",
        "acc = acc + 513",
        "acc = acc + -8 if acc > 1554",
        "acc = 3937 - acc",
        "acc = 4773 - acc if acc > 2385",
        "acc = acc + 1 if acc > 2380",
        "acc = 4765 - acc if acc < 2382",
        "acc = acc + -1 if acc < 2384",
        "acc = 4769 - acc if acc < 2385",
        "acc = acc + -359",
    ]

    item_number: int = 2026

    example_location_id = exercise_11_1_find_location_id(
        logistics_software=example_logistics_software,
        item_number=item_number,
    )

    assert example_location_id == 3545
    return (item_number,)


@app.cell
def _(item_number: int, read_data):
    logistics_software: list[str] = read_data(
        file_path="data/2026/2026_day_11.txt", separator="\n"
    )

    location_id = exercise_11_1_find_location_id(
        logistics_software=logistics_software,
        item_number=item_number
    )

    assert location_id == 19499804
    return (logistics_software,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.function
def exercise_11_2_find_location_id(
    logistics_software: list[str],
    item_number: int
) -> int:
    """ """
    return 0


@app.cell
def _(item_number: int, logistics_software: list[str]):
    location_id_2 = exercise_11_2_find_location_id(
        logistics_software=logistics_software,
        item_number=item_number
    )

    print(location_id_2)

    # assert location_id_2 == 19499804
    return


if __name__ == "__main__":
    app.run()
