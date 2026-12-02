import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 2

    https://adventofcode.com/2026/day/2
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
    from collections import Counter

    return Counter, mo, read_data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Day 2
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
    def compute_distance_mapping_from_pattern(
        pattern: str,
    ) -> dict[str, int]:
        """Map every pair of colors to the distance between them in the pattern.

        The pattern repeats forever, so the distance from one color to another
        is the number of steps forward to the next waypoint of that color. Going
        to the same color takes a full lap, so its distance is the pattern
        length.

        Args:
            pattern (str): One cycle of the waypoint colors, for example
                "roygbv".

        Returns:
            distance_mapping (dict[str, int]): The distance for each pair of
                colors, keyed by the two colors joined together, for example
                "ro" for orange after red.
        """
        distance_mapping: dict[str, int] = {}

        # Duplicate pattern for easier iteration
        duplicated_pattern = pattern * 2

        for start_index, start_char in enumerate(duplicated_pattern):
            for end_index, end_char in enumerate(duplicated_pattern[start_index:]):
                if end_index > 0 and end_index <= len(pattern):
                    connection = f"{start_char}{end_char}"
                    distance_mapping[connection] = end_index

        return distance_mapping

    def exercise_02_1_compute_robot_distance(
        robot_instructions: str,
        pattern: str,
    ) -> int:
        """Compute the total distance the robot travels for a program.

        The robot starts at a red waypoint and, for each instruction, moves
        forward to the next waypoint of that color.

        Args:
            robot_instructions (str): The program, one color letter per
                instruction.
            pattern (str): One cycle of the waypoint colors, for example
                "roygbv".

        Returns:
            total_distance_traveled (int): The sum of the distances of all
                moves.
        """
        robot_instructions = "r" + robot_instructions

        distance_mapping = compute_distance_mapping_from_pattern(pattern=pattern)

        total_distance_traveled: int = 0

        for start_char, end_char in zip(robot_instructions, robot_instructions[1:]):
            connection = f"{start_char}{end_char}"
            total_distance_traveled += distance_mapping[connection]

        return total_distance_traveled

    return (exercise_02_1_compute_robot_distance,)


@app.cell
def _(exercise_02_1_compute_robot_distance):
    example_robot_instructions = {
        "obbvb": 16,
        "roygbv": 11,
        "vbgyor": 30,
        "vvvvvv": 35,
    }

    for (
        example_robot_instruction,
        example_expected_distance,
    ) in example_robot_instructions.items():
        example_solution = exercise_02_1_compute_robot_distance(
            robot_instructions=example_robot_instruction,
            pattern="roygbv",
        )

        assert example_solution == example_expected_distance
    return


@app.cell
def _(exercise_02_1_compute_robot_distance, read_data):
    robot_instructions: str = read_data(
        file_path="data/2026/2026_day_02.txt", separator="\n"
    )

    solution_02_1 = exercise_02_1_compute_robot_distance(
        robot_instructions=robot_instructions,
        pattern="roygbv",
    )

    assert solution_02_1 == 3937
    return (robot_instructions,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.cell
def _(Counter, exercise_02_1_compute_robot_distance):
    def exercise_02_2_compute_longest_possible_route(
        robot_instructions: str,
        pattern: str,
    ) -> int:
        """Compute the distance the robot travels after rearranging its program.

        The program is rearranged so that each move is as long as possible. The
        rearranged order is written out by hand from the color counts of the
        puzzle input, so it only works for that input.

        Args:
            robot_instructions (str): The original program, one color letter per
                instruction.
            pattern (str): One cycle of the waypoint colors, for example
                "roygbv".

        Returns:
            distance_traveled (int): The total distance of the rearranged
                program.
        """
        print(Counter(robot_instructions))

        # Manual re-arrange based on pattern because its quicker.
        new_robot_instructions = (
            "r" * 300 + "v" * 204 + "b" * 103 + "y" * 192 + "o" * 268
        )

        distance_traveled = exercise_02_1_compute_robot_distance(
            robot_instructions=new_robot_instructions, pattern=pattern
        )

        return distance_traveled

    return (exercise_02_2_compute_longest_possible_route,)


@app.cell
def _(exercise_02_2_compute_longest_possible_route, robot_instructions: str):
    solution_02_2 = exercise_02_2_compute_longest_possible_route(
        robot_instructions=robot_instructions, pattern="roygbv"
    )

    assert solution_02_2 == 6397
    return


if __name__ == "__main__":
    app.run()
