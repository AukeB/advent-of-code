import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 1

    https://adventofcode.com/2026/day/1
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
    import base64
    import warnings

    import marimo as mo
    import plotly.graph_objects as go

    from aoc.utils import read_data
    from collections import Counter
    from math import prod

    return Counter, base64, go, mo, prod, read_data, warnings


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Day 1
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.cell
def _(Counter, prod):
    def compute_product_of_extreme_container_ids(
        raw_container_ids: list[str],
        n: int = 3,
        descending: bool = True,
    ) -> int:
        """Multiply together the n most or least frequent container IDs.

        Counts how often each container ID occurs, ranks the IDs by that count,
        takes the first n of the ranking, and returns the product of those IDs.

        Args:
            raw_container_ids (list[str]): Container IDs as strings (for
                example, the lines read from the puzzle input). Each is
                converted to an int.
            n (int): How many IDs to select. Defaults to 3.
            descending (bool): If True, select the n most frequent IDs. If
                False, select the n least frequent IDs. Defaults to True.

        Returns:
            int: The product of the n selected container IDs.

        Note:
            If several IDs share the same count at the cut-off, which of them is
            selected is not specified. It is assumed AoC does not allow this
            situation to exist.
        """
        # Use 'c_id' instead of 'id' because 'id()' is built-in python function.
        container_ids = [int(c_id) for c_id in raw_container_ids]
        id_counter = Counter(container_ids)

        sorted_ids: list[tuple[int, int]] = sorted(
            id_counter.items(), key=lambda item: item[1], reverse=descending
        )
        selected_ids = [c_id for c_id, _ in sorted_ids[:n]]
        multiplication_value: int = prod(selected_ids)

        return multiplication_value

    return (compute_product_of_extreme_container_ids,)


@app.cell
def _(compute_product_of_extreme_container_ids):
    example_container_ids = [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76",
    ]

    example_solution_01 = compute_product_of_extreme_container_ids(
        raw_container_ids=example_container_ids
    )

    assert example_solution_01 == 186276
    return (example_container_ids,)


@app.cell
def _(compute_product_of_extreme_container_ids, read_data):
    container_ids: list[str] = read_data(
        file_path="data/2026/2026_day_01.txt", separator="\n"
    )

    solution_01_1 = compute_product_of_extreme_container_ids(
        raw_container_ids=container_ids
    )

    assert solution_01_1 == 208811148
    return (container_ids,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.cell
def _(compute_product_of_extreme_container_ids, container_ids: list[str]):
    solution_01_2 = compute_product_of_extreme_container_ids(
        raw_container_ids=container_ids,
        descending=False,
    )

    assert solution_01_2 == 36672000
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Plotting
    """)
    return


@app.cell
def _(Counter, go):
    def plot_container_id_counts(
        raw_container_ids: list[str],
        n: int = 3,
    ) -> go.Figure:  # pyright: ignore[reportInvalidTypeForm]
        """Plot how often each container ID occurs.

        Each container ID is one bar, ordered from most to least frequent, with
        ties ordered by ID. The n most frequent IDs (part 1) and the n least
        frequent IDs (part 2) are highlighted in their own colors.

        Args:
            raw_container_ids (list[str]): Container IDs as strings (for
                example, the lines read from the puzzle input). Each is
                converted to an int.
            n (int): How many IDs to highlight at each end. Defaults to 3.

        Returns:
            figure (go.Figure): Bar chart with one bar per container ID.
        """
        container_ids = [int(c_id) for c_id in raw_container_ids]
        id_counter = Counter(container_ids)

        # Same ranking as compute_product_of_extreme_container_ids, so the
        # highlighted IDs are exactly the ones multiplied in the solutions.
        most_frequent = sorted(
            id_counter.items(), key=lambda item: item[1], reverse=True
        )
        least_frequent = sorted(id_counter.items(), key=lambda item: item[1])

        most_frequent_ids = {c_id for c_id, _ in most_frequent[:n]}
        least_frequent_ids = {
            c_id for c_id, _ in least_frequent[:n]
        } - most_frequent_ids
        other_ids = set(id_counter) - most_frequent_ids - least_frequent_ids

        ordered_ids = sorted(id_counter, key=lambda c_id: (-id_counter[c_id], c_id))
        category_order = [str(c_id) for c_id in ordered_ids]

        # The last item tells whether the legend lists the IDs. With hundreds
        # of IDs the highlighted bars are very thin, so the legend names them.
        groups = [
            (f"{n} most frequent (part 1)", "#2a9d8f", most_frequent_ids, True),
            (f"{n} least frequent (part 2)", "#e76f51", least_frequent_ids, True),
            ("Other", "#adb5bd", other_ids, False),
        ]

        figure = go.Figure()

        for name, color, group_ids, list_ids in groups:
            if not group_ids:
                continue

            ordered_group_ids = [c_id for c_id in ordered_ids if c_id in group_ids]
            labels = [str(c_id) for c_id in ordered_group_ids]
            legend_name = f"{name}: {', '.join(labels)}" if list_ids else name

            figure.add_trace(
                go.Bar(
                    x=labels,
                    y=[id_counter[c_id] for c_id in ordered_group_ids],
                    name=legend_name,
                    marker={"color": color, "line": {"width": 0}},
                    hovertemplate="Container ID %{x}<br>Count %{y}<extra></extra>",
                )
            )

        # Each category belongs to one trace only, so stacking keeps every bar
        # centred on its own ID instead of shifting it like grouped bars do.
        figure.update_layout(
            title=f"Count per container ID ({len(id_counter)} distinct IDs)",
            xaxis_title="Container ID",
            yaxis_title="Count",
            xaxis={
                "type": "category",
                "categoryorder": "array",
                "categoryarray": category_order,
            },
            barmode="stack",
            legend={"traceorder": "normal"},
            template="plotly_white",
        )

        return figure

    return (plot_container_id_counts,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Example data
    """)
    return


@app.cell
def _(example_container_ids, mo, plot_container_id_counts):
    figure_01_example = plot_container_id_counts(
        raw_container_ids=example_container_ids,
    )

    mo.accordion({"Interactive plot": figure_01_example})  # pyright: ignore[reportUnusedExpression]
    return (figure_01_example,)


@app.cell
def _(base64, figure_01_example, mo, warnings):
    # Kaleido 0.2.1 (pinned, as kaleido 1.x needs Chrome) raises a deprecation warning here.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        figure_png_01_example = figure_01_example.to_image(format="png")

    encoded_01_example = base64.b64encode(figure_png_01_example).decode()

    mo.md(
        f"![Count per container ID (example data)](data:image/png;base64,{encoded_01_example})"
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Real data
    """)
    return


@app.cell
def _(container_ids: list[str], mo, plot_container_id_counts):
    figure_01 = plot_container_id_counts(
        raw_container_ids=container_ids,
    )

    mo.accordion({"Interactive plot": figure_01})  # pyright: ignore[reportUnusedExpression]
    return (figure_01,)


@app.cell
def _(base64, figure_01, mo, warnings):
    # Kaleido 0.2.1 (pinned, as kaleido 1.x needs Chrome) raises a deprecation warning here.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        figure_png_01 = figure_01.to_image(format="png")

    encoded_01 = base64.b64encode(figure_png_01).decode()

    mo.md(f"![Count per container ID (real data)](data:image/png;base64,{encoded_01})")
    return


if __name__ == "__main__":
    app.run()
