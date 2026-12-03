import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 3

    https://adventofcode.com/2026/day/3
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
    ## Day 3
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.cell
def _():
    def find_all_squares(boolean_tree_map: list[list[bool]], x: int, y: int) -> int:
        """ """
        c1, c2, c3, c4 = [x, y], [x, y], [x, y], [x, y]
        square_counter: int = 0

        while c4[0] < len(boolean_tree_map) - 1 and c4[1] < len(boolean_tree_map) - 1:
            c2[0] += 1
            c3[1] += 1
            c4[0] += 1
            c4[1] += 1

            if (
                boolean_tree_map[c1[1]][c1[0]]
                and boolean_tree_map[c2[1]][c2[0]]
                and boolean_tree_map[c3[1]][c3[0]]
                and boolean_tree_map[c4[1]][c4[0]]
            ):
                square_counter += 1

        return square_counter

    def exercise_03_1_count_all_squares(tree_map: list[str]) -> int:
        """ """
        boolean_tree_map: list[list[bool]] = [
            [(tree == "#") for tree in row_of_trees] for row_of_trees in tree_map
        ]

        square_counter: int = 0

        for row_tree_index, row_tree in enumerate(boolean_tree_map):
            for tree_index, tree in enumerate(row_tree):
                if tree:
                    square_counter += find_all_squares(
                        boolean_tree_map=boolean_tree_map,
                        x=tree_index,
                        y=row_tree_index,
                    )

        return square_counter

    return (exercise_03_1_count_all_squares,)


@app.cell
def _(exercise_03_1_count_all_squares):
    example_tree_maps_part_1 = [
        (
            [
                "#...#",
                ".....",
                ".....",
                ".....",
                "#...#",
            ],
            1,
        ),
        (
            [
                ".#..#",
                ".....",
                ".....",
                ".#..#",
                ".....",
            ],
            1,
        ),
        (
            [
                ".....",
                ".....",
                ".##..",
                ".##..",
                ".....",
            ],
            1,
        ),
        (
            [
                "#.###",
                ".##.#",
                "##.##",
                ".#.#.",
                ".##.#",
            ],
            1,
        ),
    ]

    for example_tree_map, example_square_count in example_tree_maps_part_1:
        example_solution = exercise_03_1_count_all_squares(tree_map=example_tree_map)

        assert example_solution == example_square_count
    return


@app.cell
def _(exercise_03_1_count_all_squares, read_data):
    tree_map: list[str] = read_data(
        file_path="data/2026/2026_day_03.txt", separator="\n"
    )

    solution_03_1 = exercise_03_1_count_all_squares(tree_map=tree_map)

    assert solution_03_1 == 318
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.function
def exercise_03_2_count_all_squares_at_any_rotation(tree_map: list[str]) -> int:
    """ """
    for x in tree_map:
        print(x)
    print()


@app.cell
def _():
    example_tree_maps_part_2 = [
        (
            [
                "#...#",
                ".....",
                ".....",
                ".....",
                "#...#",
            ],
            1,
        ),
        (
            [
                ".#...",
                "....#",
                ".....",
                "#....",
                "...#.",
            ],
            1,
        ),
        (
            [
                "..#..",
                ".....",
                "#...#",
                ".....",
                "..#..",
            ],
            1,
        ),
        (
            [
                "....#..",
                ".......",
                "#......",
                ".......",
                "......#",
                ".......",
                "..#....",
            ],
            1,
        ),
        (
            [
                "#..#..#",
                ".......",
                ".......",
                "#..#..#",
                ".......",
                ".......",
                "#..#..#",
            ],
            6,
        ),
        (
            [
                "..#....",
                "....#..",
                ".#....#",
                "...#...",
                "#....#.",
                "..#....",
                "....#..",
            ],
            6,
        ),
        (
            [
                "#.###",
                ".##.#",
                "##.##",
                ".#.#.",
                ".##.#",
            ],
            5,
        ),
        (
            [
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
                "#######",
            ],
            196,
        ),
    ]

    for example_tree_map_2, example_square_count_2 in example_tree_maps_part_2:
        example_solution_2 = exercise_03_2_count_all_squares_at_any_rotation(
            tree_map=example_tree_map_2
        )

        print(example_solution_2)

        # assert example_solution == example_square_count
    return


@app.cell
def _():
    return


@app.cell
def _(exercise_03_2, puzzle_input):
    solution_03_2 = exercise_03_2(puzzle_input=puzzle_input)

    assert solution_03_2 is None
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
