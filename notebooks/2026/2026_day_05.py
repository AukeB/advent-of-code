import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 5

    https://adventofcode.com/2026/day/5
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
    ## Day 5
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
    class Microwave:
        """A fancy microwave whose buttons change the cook time on its screen.

        The screen starts at 0, and each button press changes the value on it.
        The buttons are parsed from the puzzle input, so each microwave has its
        own set of buttons.

        Attributes:
            button_data (str): The raw button labels, separated by spaces, for
                example "[9] [*9] [bksp]".
            number_of_button_presses (int): How many buttons are pressed in each
                sequence.
            cook_time (int): The value currently shown on the screen.
            buttons (list[tuple[str, int | tuple[int, int] | None]]): The parsed
                buttons, as a name and an optional value for each.

        Example:
            >>> microwave = Microwave(button_data="[9] [*9]", number_of_button_presses=2)
            >>> microwave.buttons
            [('append', 9), ('multiply', 9)]
        """

        def __init__(
            self,
            button_data: str,
            number_of_button_presses: int,
            enable_display_maximum_four_characters_limit: bool = False,
        ) -> None:
            """Store the button data and parse the buttons.

            Args:
                button_data (str): The raw button labels, separated by spaces.
                number_of_button_presses (int): How many buttons are pressed in
                    each sequence.
            """
            # Input data.
            self.button_data = button_data
            self.number_of_button_presses = number_of_button_presses
            self.cap_digits = enable_display_maximum_four_characters_limit

            # Other settings.
            self.cook_time: int = 0

            # Parse the raw button data into something we can work with.
            self.buttons: list[tuple[str, int | tuple[int, int] | None]] = (
                self.parse_buttons()
            )

        def parse_buttons(self) -> list[tuple[str, int | tuple[int, int] | None]]:
            """Turn the raw button labels into button names and values.

            The values are read from fixed positions in the labels, so every
            value must be a single digit.

            Returns:
                button_config (list[tuple[str, int | tuple[int, int] | None]]):
                    The name and value of each button, in the order of the
                    labels. Buttons without a value have None as their value.

            Raises:
                ValueError: If a button label is not a known button.
            """
            separated_buttons: list[str] = self.button_data.split()
            button_config: list[tuple[str, int | tuple[int, int] | None]] = []

            for button in separated_buttons:
                if len(button) == 3:
                    button_config.append(("append", int(button[1])))
                elif "*" in button:
                    button_config.append(("multiply", int(button[2])))
                elif "/" in button:
                    button_config.append(("divide", int(button[2])))
                elif "->" in button:
                    button_config.append(("replace", (int(button[1]), int(button[4]))))
                elif "oct" in button:
                    button_config.append(("oct", None))
                elif "bksp" in button:
                    button_config.append(("bksp", None))
                else:
                    raise ValueError("Unknown microwave button detected.")

            return button_config

        def reset_cook_time(self) -> None:
            """Set the screen back to 0."""
            self.cook_time = 0

        def press_append(self, value: int) -> None:
            """Append a digit to the screen, or replace the 0 on it.

            Args:
                value (int): The digit to append.
            """
            if self.cook_time == 0:
                self.cook_time = value
            else:
                cook_time = int(str(self.cook_time) + str(value))
                if (self.cap_digits and cook_time < int(1e4)) or not self.cap_digits:
                    self.cook_time = cook_time

        def press_multiply(self, value: int) -> None:
            """Multiply the value on the screen.

            Args:
                value (int): The number to multiply by.
            """
            cook_time = self.cook_time * value
            if (self.cap_digits and cook_time < int(1e4)) or not self.cap_digits:
                self.cook_time = cook_time

        def press_divide(self, value: int) -> None:
            """Divide the value on the screen, rounded down.

            Args:
                value (int): The number to divide by.
            """
            self.cook_time = int(self.cook_time / value)

        def press_replace(self, old_value: int, new_value: int) -> None:
            """Replace every instance of one digit on the screen with another.

            Args:
                old_value (int): The digit to replace.
                new_value (int): The digit to put in its place.
            """
            self.cook_time = int(
                str(self.cook_time).replace(str(old_value), str(new_value))
            )

        def press_decimal_to_octal(self) -> None:
            """Replace the value on the screen with its octal digits."""
            cook_time = int(oct(self.cook_time)[2:])
            if (self.cap_digits and cook_time < int(1e4)) or not self.cap_digits:
                self.cook_time = cook_time

        def press_backspace(self) -> None:
            """Remove the rightmost digit of the value on the screen.

            A value with only one digit becomes 0.
            """
            if self.cook_time < 10:
                self.cook_time = 0
            else:
                self.cook_time = int(str(self.cook_time)[0:-1])

        def execute_button_sequence(self, button_sequence: tuple) -> None:
            """Press the buttons of a sequence one after another.

            The presses start from the value currently on the screen.

            Args:
                button_sequence (tuple): The name and value of each button to
                    press, in order.

            Raises:
                ValueError: If a button name is not a known button.
            """
            for button_name, button_value in button_sequence:
                if button_name == "append":
                    self.press_append(button_value)
                elif button_name == "multiply":
                    self.press_multiply(button_value)
                elif button_name == "divide":
                    self.press_divide(button_value)
                elif button_name == "replace":
                    self.press_replace(
                        old_value=button_value[0],
                        new_value=button_value[1],
                    )
                elif button_name == "oct":
                    self.press_decimal_to_octal()
                elif button_name == "bksp":
                    self.press_backspace()
                else:
                    raise ValueError("Unknown microwave button detected.")

        def press_all_possible_button_combinations(self) -> int:
            """Sum the distinct cook times reachable with every button sequence.

            Every sequence of exactly number_of_button_presses buttons is
            pressed, each starting from a screen showing 0. The cook times are
            collected in a set, so each reachable cook time is counted once.

            Returns:
                sum_of_all_cooking_times (int): The sum of the distinct cook
                    times.
            """
            all_button_presses = product(
                self.buttons, repeat=self.number_of_button_presses
            )
            all_unique_cooking_times = set()

            for button_sequence in all_button_presses:
                self.execute_button_sequence(button_sequence=button_sequence)
                all_unique_cooking_times.add(self.cook_time)
                self.reset_cook_time()

            sum_of_all_cooking_times = sum(all_unique_cooking_times)

            return sum_of_all_cooking_times

    return (Microwave,)


@app.cell
def _(Microwave):
    example_microwave_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    example_number_of_button_presses: int = 3

    example_microwave = Microwave(
        button_data=example_microwave_buttons,
        number_of_button_presses=example_number_of_button_presses,
    )

    example_sum_of_all_cooking_times = (
        example_microwave.press_all_possible_button_combinations()
    )

    assert example_sum_of_all_cooking_times == 4268
    return (example_microwave_buttons,)


@app.cell
def _(Microwave, read_data):
    microwave_buttons: list[str] = read_data(
        file_path="data/2026/2026_day_05.txt", separator="\n"
    )
    number_of_button_presses: int = 3

    microwave = Microwave(
        button_data=microwave_buttons,
        number_of_button_presses=number_of_button_presses,
    )

    sum_of_all_cooking_times = microwave.press_all_possible_button_combinations()

    assert sum_of_all_cooking_times == 17661
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.cell
def _(Microwave, example_microwave_buttons):
    # This does not work, as expected.
    # Currently thinking about whether memoization could solve this, not sure.

    example_number_of_button_presses_p2: int = 7

    example_microwave_p2 = Microwave(
        button_data=example_microwave_buttons,
        number_of_button_presses=example_number_of_button_presses_p2,
        enable_display_maximum_four_characters_limit=True,
    )

    example_sum_of_all_cooking_times_p2 = (
        example_microwave_p2.press_all_possible_button_combinations()
    )

    print(f"{example_sum_of_all_cooking_times_p2}")
    return


if __name__ == "__main__":
    app.run()
