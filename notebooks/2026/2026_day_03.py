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


@app.cell
def _():
    def find_all_rotated_squares(boolean_tree_map: list[list[bool]], x: int, y: int, unique_coordinates: set) -> int:
        """ """
        square_counter: int = 0

        print()
        print(f"{x=}, {y=}")
    
        for c2_y in range(y, len(boolean_tree_map)):
            for c2_x in range(x, len(boolean_tree_map)):
                if boolean_tree_map[c2_y][c2_x] and (c2_y != y or c2_x != x):
                    print(f" {c2_x=}, {c2_y=}")
                    relative_coordinates = (c2_x - x, c2_y - y)
                    c3 = (c2_x - relative_coordinates[1], c2_y + relative_coordinates[0])
                    c4 = (c3[0] - relative_coordinates[0], c3[1] - relative_coordinates[1])

                    if (
                        c3[0] >= 0 and c3[0] < len(boolean_tree_map) and
                        c3[1] >= 0 and c3[1] < len(boolean_tree_map) and
                        c4[0] >= 0 and c4[0] < len(boolean_tree_map) and
                        c4[1] >= 0 and c4[1] < len(boolean_tree_map) and
                        boolean_tree_map[c3[1]][c3[0]] and
                        boolean_tree_map[c4[1]][c4[0]]
                    ):
                        print(f"  {c3[0]=}, {c3[1]=}")
                        print(f"  {c4[0]=}, {c4[1]=}")
                        c1_sorted = tuple(sorted((x, y)))
                        c2_sorted = tuple(sorted((c2_x, c2_y)))
                        c3_sorted = tuple(sorted((c3[0], c3[1])))
                        c4_sorted = tuple(sorted((c4[0], c4[1])))
                    
                        all_coordinates = tuple(sorted((c1_sorted, c2_sorted, c3_sorted, c4_sorted)))
                        print(f"   {unique_coordinates}")
                        print(f"   {all_coordinates}")
                    
                        if all_coordinates not in unique_coordinates:
                            print(f"   unique")
                            unique_coordinates.add(all_coordinates)
                            square_counter += 1
                    
        return square_counter, unique_coordinates


    # 3, 1     ->  x,  y
    # -1, 3    -> -y,  x
    # -3, -1   -> -x, -y
    # 1, -3    ->  y, -x
    return (find_all_rotated_squares,)


@app.cell
def _(find_all_rotated_squares):
    def exercise_03_2_count_all_squares_at_any_rotation(tree_map: list[str]) -> int:
        """ """
        boolean_tree_map: list[list[bool]] = [
            [(tree == "#") for tree in row_of_trees] for row_of_trees in tree_map
        ]

        total_square_counter: int = 0
        all_unique_coordinates = set()

        for row_tree_index, row_tree in enumerate(boolean_tree_map):
            for tree_index, tree in enumerate(row_tree):
                if tree:
                    square_counter, unique_coordinates = find_all_rotated_squares(
                        boolean_tree_map=boolean_tree_map,
                        x=tree_index,
                        y=row_tree_index,
                        unique_coordinates=all_unique_coordinates
                    )

                    total_square_counter += square_counter

                    if unique_coordinates:
                        all_unique_coordinates.update(unique_coordinates)

        return total_square_counter

    return (exercise_03_2_count_all_squares_at_any_rotation,)


@app.cell
def _(exercise_03_2_count_all_squares_at_any_rotation):
    example_tree_maps_part_2 = [
        # (
        #     [
        #         "#...#",
        #         ".....",
        #         ".....",
        #         ".....",
        #         "#...#",
        #     ],
        #     1,
        # ),
        # (
        #     [
        #         ".#...", # 3, 1     ->  x,  y
        #         "....#", # -1, 3    -> -y,  x
        #         ".....", # -3, -1   -> -x, -y
        #         "#....", # 1, -3    ->  y, -x
        #         "...#.",
        #     ],
        #     1,
        # ),
        # (
        #     [
        #         "..#..",
        #         ".....",
        #         "#...#",
        #         ".....",
        #         "..#..",
        #     ],
        #     1,
        # ),
        # (
        #     [
        #         "....#..",
        #         ".......",
        #         "#......",
        #         ".......",
        #         "......#",
        #         ".......",
        #         "..#....",
        #     ],
        #     1,
        # ),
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
    #     (
    #         [
    #             "..#....",
    #             "....#..",
    #             ".#....#",
    #             "...#...",
    #             "#....#.",
    #             "..#....",
    #             "....#..",
    #         ],
    #         6,
    #     ),
    #     (
    #         [
    #             "#.###",
    #             ".##.#",
    #             "##.##",
    #             ".#.#.",
    #             ".##.#",
    #         ],
    #         5,
    #     ),
    #     (
    #         [
    #             "#######",
    #             "#######",
    #             "#######",
    #             "#######",
    #             "#######",
    #             "#######",
    #             "#######",
    #         ],
    #         196,
    #     ),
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


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
