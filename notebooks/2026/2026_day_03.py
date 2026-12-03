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
    from collections import namedtuple

    return mo, namedtuple, read_data


@app.cell
def _(namedtuple):
    Coordinate = namedtuple("Coordinate", "x y")
    return (Coordinate,)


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
def _(Coordinate):
    def find_all_squares(boolean_tree_map: list[list[bool]], x: int, y: int) -> int:
        """Count the grid-aligned squares with their top-left corner at (x, y).

        Starting from a side length of 1, the square is grown one step at a time
        until its bottom-right corner reaches the right or bottom edge of the
        map. For each size, the square counts when all four corners are trees.

        Args:
            boolean_tree_map (list[list[bool]]): The map as rows of booleans,
                where True is a tree.
            x (int): Column of the top-left corner.
            y (int): Row of the top-left corner.

        Returns:
            square_counter (int): The number of squares with all four corners on
                trees.
        """
        c1 = c2 = c3 = c4 = Coordinate(x, y)  # 'c' stands for corner.
        square_counter: int = 0

        while c4.x < len(boolean_tree_map[0]) - 1 and c4.y < len(boolean_tree_map) - 1:
            c2 = Coordinate(c2.x + 1, c2.y)
            c3 = Coordinate(c3.x, c3.y + 1)
            c4 = Coordinate(c4.x + 1, c4.y + 1)

            if (
                boolean_tree_map[c1.y][c1.x]
                and boolean_tree_map[c2.y][c2.x]
                and boolean_tree_map[c3.y][c3.x]
                and boolean_tree_map[c4.y][c4.x]
            ):
                square_counter += 1

        return square_counter

    def exercise_03_1_count_all_squares(tree_map: list[str]) -> int:
        """Count the grid-aligned squares with a tree on each of the four
        corners.

        The map is converted to booleans, and every tree is used as the top-left
        corner of the squares that find_all_squares counts. Each square has
        exactly one top-left corner, so every square is counted once.

        Args:
            tree_map (list[str]): The map as rows of text, where "#" is a tree
                and "." is ground.

        Returns:
            total_square_counter (int): The number of squares in the whole map.
        """
        boolean_tree_map: list[list[bool]] = [
            [(tree == "#") for tree in row_of_trees] for row_of_trees in tree_map
        ]

        total_square_counter: int = 0

        for row_tree_index, row_tree in enumerate(boolean_tree_map):
            for tree_index, tree in enumerate(row_tree):
                if tree:
                    square_counter = find_all_squares(
                        boolean_tree_map=boolean_tree_map,
                        x=tree_index,
                        y=row_tree_index,
                    )

                    total_square_counter += square_counter

        return total_square_counter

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
    return (tree_map,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.cell
def _(Coordinate):
    def find_all_rotated_squares(
        boolean_tree_map: list[list[bool]], x: int, y: int, unique_coordinates: set
    ) -> int:
        """Count the new squares, at any rotation, that have a corner at (x, y).

        The tree at (x, y) is the first corner. Every other tree at or to the
        right of column x and at or below row y is tried as the second corner.
        The step from the first to the second corner is one side of the square.
        Turning that side by 90 degrees and taking it from the second corner
        gives the third corner. Taking the first side backwards from the third
        corner gives the fourth corner. The square counts when the third and
        fourth corners lie on the map and are trees.

        The same square can be found from more than one starting tree, or twice
        from the same tree, as happens with grid-aligned squares. Each square is
        stored as its sorted corners in unique_coordinates, and a square that is
        already in the set is not counted again.

        Args:
            boolean_tree_map (list[list[bool]]): The map as rows of booleans,
                where True is a tree.
            x (int): Column of the first corner.
            y (int): Row of the first corner.
            unique_coordinates (set): The squares found so far, each as a sorted
                tuple of its four corners. New squares are added to this set in
                place.

        Returns:
            square_counter (int): The number of new squares found from (x, y).
        """
        square_counter: int = 0
        c1 = Coordinate(x, y)

        for c2_y in range(y, len(boolean_tree_map)):
            for c2_x in range(x, len(boolean_tree_map[0])):
                c2 = Coordinate(c2_x, c2_y)

                if boolean_tree_map[c2.y][c2.x] and c2 != c1:
                    relative_coordinates = Coordinate(c2.x - c1.x, c2.y - c1.y)
                    c3 = Coordinate(
                        c2.x - relative_coordinates.y, c2.y + relative_coordinates.x
                    )
                    c4 = Coordinate(
                        c3.x - relative_coordinates.x, c3.y - relative_coordinates.y
                    )

                    if (
                        c3.x >= 0
                        and c3.x < len(boolean_tree_map[0])
                        and c3.y >= 0
                        and c3.y < len(boolean_tree_map)
                        and c4.x >= 0
                        and c4.x < len(boolean_tree_map[0])
                        and c4.y >= 0
                        and c4.y < len(boolean_tree_map)
                        and boolean_tree_map[c3.y][c3.x]
                        and boolean_tree_map[c4.y][c4.x]
                    ):
                        coordinates = tuple(sorted((c1, c2, c3, c4)))

                        if coordinates not in unique_coordinates:
                            unique_coordinates.add(coordinates)
                            square_counter += 1

        return square_counter

    return (find_all_rotated_squares,)


@app.cell
def _(find_all_rotated_squares):
    def exercise_03_2_count_all_squares_at_any_rotation(tree_map: list[str]) -> int:
        """Count the squares at any rotation with a tree on each of the four
        corners.

        The map is converted to booleans, and every tree is used as the first
        corner in find_all_rotated_squares. A single set of found squares is
        shared by all calls, so a square found from several of its corners is
        counted once.

        Args:
            tree_map (list[str]): The map as rows of text, where "#" is a tree
                and "." is ground.

        Returns:
            total_square_counter (int): The number of squares in the whole map.
        """
        boolean_tree_map: list[list[bool]] = [
            [(tree == "#") for tree in row_of_trees] for row_of_trees in tree_map
        ]

        total_square_counter: int = 0
        all_unique_coordinates = set()

        for row_tree_index, row_tree in enumerate(boolean_tree_map):
            for tree_index, tree in enumerate(row_tree):
                if tree:
                    square_counter = find_all_rotated_squares(
                        boolean_tree_map=boolean_tree_map,
                        x=tree_index,
                        y=row_tree_index,
                        unique_coordinates=all_unique_coordinates,
                    )

                    total_square_counter += square_counter

        return total_square_counter

    return (exercise_03_2_count_all_squares_at_any_rotation,)


@app.cell
def _(exercise_03_2_count_all_squares_at_any_rotation):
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
                ".#...",  #  3,  1    ->    x,  y
                "....#",  # -1,  3    ->   -y,  x
                ".....",  # -3, -1    ->   -x, -y
                "#....",  #  1, -3    ->    y, -x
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

        assert example_solution_2 == example_square_count_2
    return


@app.cell
def _(exercise_03_2_count_all_squares_at_any_rotation, tree_map: list[str]):
    solution_03_2 = exercise_03_2_count_all_squares_at_any_rotation(tree_map=tree_map)

    assert solution_03_2 == 1284
    return


if __name__ == "__main__":
    app.run()
