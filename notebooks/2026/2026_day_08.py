import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 8

    https://adventofcode.com/2026/day/8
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
    ## Day 8
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.function
def exercise_08_1_determine_password(algorithm_instructions: list[str]) -> str:
    """ """
    parsed_instructions: dict[str, str | int] = {}
    split_value: str = ": "

    seed = algorithm_instructions[0].split(split_value)[1]
    password_start = int(algorithm_instructions[1].split(split_value)[1])
    password_length = int(algorithm_instructions[2].split(split_value)[1])
    
    current_value = seed
    password_end: int = password_start + password_length - 1
    n: int = 1 

    while len(current_value) < password_end:
        next_part = current_value[n-1:n+n-1][::-1]
        current_value += next_part
        n += 1

    print(n, len(current_value))

    password = current_value[password_start - 1:password_end]

    return password


@app.cell
def _():
    example_algorithm_instructions: list[str] = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8",
    ]

    example_password = exercise_08_1_determine_password(
        algorithm_instructions=example_algorithm_instructions
    )

    assert example_password == "dceacbed"
    return


@app.cell
def _(read_data):
    algorithm_instructions: list[str] = read_data(
        file_path="data/2026/2026_day_08.txt", separator="\n"
    )

    password = exercise_08_1_determine_password(
        algorithm_instructions=algorithm_instructions
    )

    assert password == "mhsvkpmhfdvksdpm"
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.function
def exercise_08_2_determine_password(algorithm_instructions: list[str]) -> str:
    """ """
    parsed_instructions: dict[str, str | int] = {}
    split_value: str = ": "

    seed = algorithm_instructions[0].split(split_value)[1]
    password_start = int(algorithm_instructions[1].split(split_value)[1])
    password_length = int(algorithm_instructions[2].split(split_value)[1])
    
    current_value = seed
    password_end: int = password_start + password_length - 1
    n: int = 1 

    # while len(current_value) < password_end:
    for i in range(15):
        next_part = current_value[n-1:n+n-1][::-1]
        next_part_not_reversed = current_value[n-1:n+n-1]
        print(i, current_value, next_part)
        current_value += next_part

        # print(i, " "*i, f"{next_part_not_reversed}")
        print(n-1, n+n-1, len(current_value), f"{next_part_not_reversed}")
        print()
        
        n += 1

    password = current_value[password_start - 1:password_end]

    return password


@app.cell
def _():
    algorithm_instructions_part_2: list[str] = [
        "Seed: vvv",
        "Password start: 1000001666", # need method to work with adding 4 zeros more.
        "Password length: 16",
    ]

    # 10000000001666

    password_part_2 = exercise_08_2_determine_password(
        algorithm_instructions=algorithm_instructions_part_2
    )

    print()
    print(f"{password_part_2=}")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
