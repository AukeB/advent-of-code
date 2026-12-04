import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 4

    https://adventofcode.com/2026/day/4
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
    from itertools import product

    return mo, product, read_data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Day 4
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.cell
def _(product):
    def find_shortest_pattern_length(barcode: list[int]) -> int:
        """Find the length of the shortest repeating pattern in the barcode.

        Each candidate pattern is the start of the barcode, from length 1
        upwards. The barcode is cut into chunks of the candidate's length, and
        the candidate is valid when every chunk matches it. The last chunk can
        be shorter, so it is compared with the same number of colors from the
        start of the pattern.

        Args:
            barcode (list[int]): The colors of the barcode, as integers.

        Returns:
            pattern_length (int): The length of the shortest valid pattern. The
                whole barcode is always a valid pattern, so an answer is always
                found.
        """
        for pattern_length in range(1, len(barcode) + 1):
            pattern = barcode[:pattern_length]
            chunks = [
                barcode[start : start + pattern_length]
                for start in range(0, len(barcode), pattern_length)
            ]

            valid_pattern = True

            for chunk in chunks:
                if len(pattern) == len(chunk) and pattern != chunk:
                    valid_pattern = False
                else:
                    expected_chunk = pattern[0 : len(chunk)]
                    if expected_chunk != chunk:
                        valid_pattern = False

            if valid_pattern:
                return pattern_length

        # Not reached: a pattern as long as the barcode always matches. This
        # return only tells the type checkers that the function returns an int.
        return len(barcode)

    def find_fewest_instructions_for_barcode(
        barcode: list[int],
        allowed_colors: list[int],
    ) -> int:
        """Find the fewest instructions for a barcode with unknown colors.

        The unknown colors (stored as 6) are filled in with every combination of
        the allowed colors. For each filled-in barcode the shortest pattern
        length is found, and the smallest of those lengths is returned.

        Args:
            barcode (list[int]): The colors of the barcode, as integers. The
                value 6 marks an unknown color.
            allowed_colors (list[int]): The colors that can replace the unknown
                ones. If it is empty, the unknown colors are replaced by 0.

        Returns:
            fewest_instructions (int): The shortest pattern length over all
                filled-in barcodes.
        """
        if not allowed_colors:
            allowed_colors = [0]

        number_illegible_colors = barcode.count(6)
        all_possible_combinations = list(
            product(allowed_colors, repeat=number_illegible_colors)
        )

        fewest_instructions: int = len(barcode)

        for combination in all_possible_combinations:
            new_barcode = []
            replacement_index: int = 0

            for color in barcode:
                if color == 6:
                    new_barcode.append(combination[replacement_index])
                    replacement_index += 1
                else:
                    new_barcode.append(color)

            length_shortest_pattern = find_shortest_pattern_length(
                barcode=new_barcode,
            )

            if length_shortest_pattern < fewest_instructions:
                fewest_instructions = length_shortest_pattern

        return fewest_instructions

    def exercise_04_1_total_fewest_instructions(barcode_data: list[str]) -> int:
        """Add up the fewest instructions of every barcode in the puzzle input.

        Each color letter is mapped to an integer, and "?" is mapped to 6. The
        known colors of each barcode are passed on as the allowed colors for its
        unknown ones.

        Args:
            barcode_data (list[str]): One barcode per line, as color letters and
                "?" for unknown colors.

        Returns:
            total_number_of_instructions (int): The sum of the fewest
                instructions of all barcodes.
        """
        barcode_int_mapping = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5,
            "?": 6,
        }

        barcode_int_data = [
            [barcode_int_mapping[color] for color in barcode_row]
            for barcode_row in barcode_data
        ]

        total_number_of_instructions: int = 0

        for barcode in barcode_int_data:
            unique_colors = [color for color in list(set(barcode)) if color != 6]

            number_of_instructions = find_fewest_instructions_for_barcode(
                barcode=barcode,
                allowed_colors=unique_colors,
            )

            total_number_of_instructions += number_of_instructions

        return total_number_of_instructions

    return (exercise_04_1_total_fewest_instructions,)


@app.cell
def _(exercise_04_1_total_fewest_instructions, read_data):
    barcode_data: list[str] = read_data(
        file_path="data/2026/2026_day_04.txt", separator="\n"
    )

    solution_04_1 = exercise_04_1_total_fewest_instructions(barcode_data=barcode_data)

    assert solution_04_1 == 7971
    return (barcode_data,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.function
def exercise_04_2_total_fewest_instructions(raw_barcode: str) -> int:
    """Find the fewest instructions for one very long barcode.

    Each candidate pattern length is tried from 1 upwards. The barcode is cut
    into chunks of that length, and the last chunk is padded with unknown colors
    (6) to the full length, so the chunks form the rows of a grid. Each column
    of the grid is one instruction of the pattern. The length is valid when, in
    every column, all known colors are the same: the unknown colors can then be
    filled in with that color.

    Args:
        raw_barcode (str): The barcode as color letters, with "?" for unknown
            colors.

    Returns:
        pattern_length (int): The shortest valid pattern length. The whole
            barcode is always a valid pattern, so an answer is always found.
    """
    barcode_int_mapping = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "?": 6,
    }

    barcode = [barcode_int_mapping[color] for color in raw_barcode]

    for pattern_length in range(1, len(barcode) + 1):
        chunks = [
            barcode[start : start + pattern_length]
            for start in range(0, len(barcode), pattern_length)
        ]

        # Pad question marks / sixes at the end of chunk so we dont
        # have to deal with edge case while iterating.
        while len(chunks[-1]) < len(chunks[0]):
            chunks[-1].append(6)

        valid_pattern: bool = True

        for col_index in range(len(chunks[0])):
            # Stays 0 when the column has only unknown colors. The comparison
            # below is then never reached, because every color equals 6.
            first_non_question_mark_row_index: int = 0

            for row_index in range(0, len(chunks)):
                if chunks[row_index][col_index] != 6:
                    first_non_question_mark_row_index: int = row_index

            for row_index in range(0, len(chunks)):
                if (
                    chunks[row_index][col_index] == 6
                    or chunks[row_index][col_index]
                    == chunks[first_non_question_mark_row_index][col_index]
                ):
                    pass
                else:
                    valid_pattern = False

        if valid_pattern:
            return pattern_length

    # Not reached: a pattern as long as the barcode always matches. This
    # return only tells the type checkers that the function returns an int.
    return len(barcode)


@app.cell
def _(barcode_data: list[str]):
    very_long_barcode = "".join(barcode_data)

    solution_04_2 = exercise_04_2_total_fewest_instructions(
        raw_barcode=very_long_barcode
    )

    assert solution_04_2 == 1655
    return


if __name__ == "__main__":
    app.run()
