import marimo

__generated_with = "0.25.1"
app = marimo.App(width="columns")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Advent of Code 2026 - Day 6

    https://adventofcode.com/2026/day/6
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
    ## Day 6
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 1 - Solution
    """)
    return


@app.function
def exercise_06_1_untangle_wires_to_find_middle_light(wire_manual: list[str]) -> int:
    """Find the ID of the light exactly in the middle of the airfield grid.

    The airfield lights form a square grid, and each light is wired to the
    lights orthogonally next to it. Connections aren't directional, but the
    manual can list one under only one of its two lights, so the connections are
    first stored in both directions. A corner light then has 2 connections and
    an edge light has 3, and together they form the outer ring of the grid. Each
    next ring is made of the lights wired to the previous ring that were not
    seen yet, until a ring of a single light is left: the middle light.

    Args:
        wire_manual (list[str]): The instruction manual, one line per light,
            such as "5-7,6,2": the ID of a light, a dash, and the IDs of the
            lights it is connected to.

    Returns:
        middle_ring_id (int): The ID of the light in the middle of the grid.
    """
    # Parsing input data into dictionary.
    wire_connections: dict[int, list[int]] = {}

    for raw_wire_connections in wire_manual:
        input_id, output_ids = raw_wire_connections.split("-")
        wire_connections[int(input_id)] = [
            int(wire_id) for wire_id in output_ids.split(",")
        ]

    # This part makes sure the wire connections are complete. If a connection
    # is only shown as '1-2', this part makes sure '2-1' is also registered, so
    # all connections are documented in both directions.
    augmented_wire_connections: dict[int, list[int]] = {}

    for input_id, output_ids in wire_connections.items():
        if input_id not in augmented_wire_connections.keys():
            augmented_wire_connections[input_id] = output_ids
        else:
            augmented_wire_connections[input_id] += output_ids
        for output_id in output_ids:
            if output_id not in augmented_wire_connections.keys():
                augmented_wire_connections[output_id] = [input_id]
            else:
                augmented_wire_connections[output_id].append(input_id)

    corner_ids: list[int] = [
        k for k, v in augmented_wire_connections.items() if len(v) == 2
    ]
    edge_ids: list[int] = [
        k for k, v in augmented_wire_connections.items() if len(v) == 3
    ]

    encountered_ids = ring_ids = set(corner_ids + edge_ids)

    # We're going to iterate in 'rings' from the most outer ring (corners +
    # edges), to the 'inner rings'. Since wires make up a square grid, you
    # will always end with a single integer, which is the middle wire.
    while len(ring_ids) != 1:
        inner_ring_ids = set()

        for edge_id in ring_ids:
            for output_id in augmented_wire_connections[edge_id]:
                if output_id not in encountered_ids:
                    inner_ring_ids.add(output_id)

        encountered_ids.update(inner_ring_ids)
        ring_ids = inner_ring_ids

    middle_ring_id = ring_ids.pop()

    return middle_ring_id


@app.cell
def _():
    example_wire_manual = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
    ]

    example_id_light_middle_grid = exercise_06_1_untangle_wires_to_find_middle_light(
        wire_manual=example_wire_manual
    )

    assert example_id_light_middle_grid == 6
    return (example_wire_manual,)


@app.cell
def _(read_data):
    wire_manual: list[str] = read_data(
        file_path="data/2026/2026_day_06.txt", separator="\n"
    )

    id_light_middle_grid = exercise_06_1_untangle_wires_to_find_middle_light(
        wire_manual=wire_manual
    )

    assert id_light_middle_grid == 1594
    return (wire_manual,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Part 2 - Solution
    """)
    return


@app.class_definition
class WireGrid:
    """The airfield lighting grid, untangled and set in the right orientation.

    The instruction manual only says which lights are wired together, not where
    they are. Laying out the outer ring from a corner, and the inner rings from
    there, gives the shape of the grid, but it can still be rotated and flipped.
    So each of the 8 orientations (4 starting corners, 2 directions) is tried,
    until the offsets between lights 1, 2 and 3 match the coordinates the
    lighting system puts them at. The coordinates of any other light, such as
    light 2026, then follow from those of the reference lights.

    Coordinates are pairs in the same order as the puzzle writes them, so light
    1 at "47,30" is (47, 30). Which grid axis each number belongs to doesn't
    matter: swapping the two numbers is one more flip of the grid, and the
    orientation search covers it.

    Attributes:
        wire_manual (list[str]): The instruction manual, one line per light,
            such as "5-7,6,2".
        reference_coordinates (dict[int, tuple[int, int]]): The coordinates the
            lighting system puts lights 1, 2 and 3 at, keyed by light ID.
        light_id (int): The ID of the light to find the coordinates of, 2026 in
            the puzzle.
        wire_connections (dict[int, list[int]]): The connections of each light
            as listed in the manual.
        augmented_wire_connections (dict[int, list[int]]): The connections of
            each light in both directions, so each light lists every light it is
            wired to.
        grid_size (int): The number of lights along one side of the grid.
        corner_ids (list[int]): The IDs of the 4 corner lights, which have 2
            connections.
        edge_ids (list[int]): The IDs of the other lights on the outer ring,
            which have 3 connections.
        coordinates (dict[int, tuple[int, int]]): The (x, y) position in the
            untangled grid of each light placed so far, keyed by light ID. After
            translate_to_reference_coordinates, the coordinates in the lighting
            system instead.
        coordinate_grid (list[list[int | None]]): The untangled grid as rows,
            with a light ID on each placed position and None elsewhere.
        reference_offsets (dict[tuple[int, int], tuple[int, int]]): The (dx, dy)
            offsets from light 1 to light 2 and from light 2 to light 3, keyed
            by the pair of light IDs.

    Example:
        >>> wire_manual = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        >>> wire_grid = WireGrid(
        ...     wire_manual=wire_manual,
        ...     reference_coordinates={1: (11, 20), 2: (10, 22), 3: (12, 20)},
        ...     light_id=7,
        ... )
        >>> wire_grid.orient_grid_to_find_light_coordinates()
        (12, 22)
    """

    def __init__(
        self,
        wire_manual: list[str],
        reference_coordinates: dict[int, tuple[int, int]],
        light_id: int,
    ) -> None:
        """Read the instruction manual and prepare an empty grid.

        Args:
            wire_manual (list[str]): The instruction manual, one line per light,
                such as "5-7,6,2".
            reference_coordinates (dict[int, tuple[int, int]]): The coordinates
                the lighting system puts lights 1, 2 and 3 at, keyed by light
                ID, in the same order as the puzzle.
            light_id (int): The ID of the light to find the coordinates of.
        """
        # Input data.
        self.wire_manual = wire_manual
        self.reference_coordinates = reference_coordinates
        self.light_id = light_id

        # Parse the manual and establish all connections in both directions.
        self.wire_connections: dict[int, list[int]] = self.parse_manual()
        self.augmented_wire_connections: dict[int, list[int]] = (
            self.augment_wire_connections()
        )

        # Obtain grid size from number of nodes since it is complete now.
        self.grid_size: int = int(len(self.augmented_wire_connections.keys()) ** 0.5)

        # Obtain corner and edge ids.
        self.corner_ids: list[int] = [
            k for k, v in self.augmented_wire_connections.items() if len(v) == 2
        ]
        self.edge_ids: list[int] = [
            k for k, v in self.augmented_wire_connections.items() if len(v) == 3
        ]

        # Initiate coordinate grid.
        self.coordinates: dict[int, tuple[int, int]] = {}
        self.coordinate_grid: list[list[int | None]] = [
            [None] * self.grid_size for _ in range(self.grid_size)
        ]

        # Compute the offsets between the reference coordinates.
        self.reference_offsets = self.compute_reference_offsets()

    def parse_manual(self) -> dict[int, list[int]]:
        """Read the connections of each light from the instruction manual.

        Returns:
            wire_connections (dict[int, list[int]]): The IDs of the lights each
                light is connected to, keyed by light ID, exactly as listed in
                the manual.
        """
        wire_connections: dict[int, list[int]] = {}

        for raw_wire_connections in self.wire_manual:
            input_id, output_ids = raw_wire_connections.split("-")
            wire_connections[int(input_id)] = [
                int(wire_id) for wire_id in output_ids.split(",")
            ]

        return wire_connections

    def augment_wire_connections(self) -> dict[int, list[int]]:
        """Store every connection in both directions.

        Connections aren't directional, but the manual can list one under only
        one of its two lights. If it says "1-2", light 2 is also given light 1
        as a connection.

        Returns:
            augmented_wire_connections (dict[int, list[int]]): Every light each
                light is wired to, keyed by light ID.
        """
        augmented_wire_connections: dict[int, list[int]] = {}

        for input_id, output_ids in self.wire_connections.items():
            if input_id not in augmented_wire_connections.keys():
                augmented_wire_connections[input_id] = output_ids
            else:
                augmented_wire_connections[input_id] += output_ids
            for output_id in output_ids:
                if output_id not in augmented_wire_connections.keys():
                    augmented_wire_connections[output_id] = [input_id]
                else:
                    augmented_wire_connections[output_id].append(input_id)

        return augmented_wire_connections

    def compute_reference_offsets(self) -> dict[tuple[int, int], tuple[int, int]]:
        """Compute the offsets between the reference lights 1, 2 and 3.

        An offset doesn't depend on where the grid is placed, only on its
        orientation, so the offsets can be compared with the untangled grid,
        which starts at (0, 0). Two offsets are enough: from light 1 to light 2,
        and from light 2 to light 3.

        Returns:
            reference_offsets (dict[tuple[int, int], tuple[int, int]]): The (dx,
                dy) offset from the first to the second light of each pair,
                keyed by the pair of light IDs.
        """
        reference_offsets = {}
        reference_items = self.reference_coordinates.items()
        reference_list = list(reference_items)

        for (light_id_1, ref_coord_1), (light_id_2, ref_coord_2) in zip(
            reference_list, reference_list[1:]
        ):
            reference_offsets[(light_id_1, light_id_2)] = (
                ref_coord_2[0] - ref_coord_1[0],
                ref_coord_2[1] - ref_coord_1[1],
            )

        return reference_offsets

    def obtain_corner_and_edge_coordinates(
        self,
        rotation_value: int,
        mirror_value: int,
    ) -> None:
        """Lay out the outer ring of lights in one of the 8 orientations.

        The lights placed by an earlier orientation are cleared first, so each
        orientation starts from an empty grid.

        The chain starts at a corner light and one of the 2 lights it is wired
        to, then follows the wires along the corner and edge lights not visited
        yet, all the way around the ring. The chain is laid out from (0, 0):
        along the top row, down the right column, back along the bottom row and
        up the left column.

        Args:
            rotation_value (int): Which of the 4 corner lights goes at (0, 0).
            mirror_value (int): Which of the 2 lights wired to that corner goes
                next to it on the top row. The other one ends up in the left
                column, so this decides whether the grid is flipped.
        """
        # Clear the previous attempt, so every light is placed again.
        self.coordinates = {}
        self.coordinate_grid = [[None] * self.grid_size for _ in range(self.grid_size)]

        id_chain: list[int] = []
        corner_and_edge_ids = self.corner_ids + self.edge_ids

        # Intialize id_chain based on rotation and mirror value.
        id_chain.append(self.corner_ids[rotation_value])
        neighbor = self.augmented_wire_connections[id_chain[-1]][mirror_value]
        id_chain.append(neighbor)

        while neighbor:
            neighbors = self.augmented_wire_connections[id_chain[-1]]
            neighbor = [  # Always has one element, except when loop ends.
                x for x in neighbors if x in corner_and_edge_ids and x not in id_chain
            ]

            if neighbor:
                id_chain.append(neighbor[0])

        # Infer coordinates based on grid size.
        coordinate_mapping: list[tuple[int, int]] = (
            [(x, 0) for x in range(self.grid_size)]
            + [(self.grid_size - 1, y) for y in range(1, self.grid_size)]
            + [(x, self.grid_size - 1) for x in range(self.grid_size - 2, -1, -1)]
            + [(0, y) for y in range(self.grid_size - 2, 0, -1)]
        )

        for light_id, (x, y) in zip(id_chain, coordinate_mapping):
            self.coordinates[light_id] = (x, y)
            self.coordinate_grid[y][x] = light_id

    def obtain_neighbor_coordinates(
        self, coordinate: tuple[int, int]
    ) -> list[tuple[int, int]]:
        """Find the positions orthogonally next to a position in the grid.

        Args:
            coordinate (tuple[int, int]): The (x, y) position.

        Returns:
            neighbor_coordinates (list[tuple[int, int]]): The positions to the
                right, below, left and above it that lie inside the grid.
        """
        neighbor_coordinates = [
            (coordinate[0] + 1, coordinate[1]),
            (coordinate[0], coordinate[1] + 1),
            (coordinate[0] - 1, coordinate[1]),
            (coordinate[0], coordinate[1] - 1),
        ]

        neighbor_coordinates = [
            (x, y)
            for (x, y) in neighbor_coordinates
            if x >= 0 and x < self.grid_size and y >= 0 and y < self.grid_size
        ]

        return neighbor_coordinates

    def obtain_all_remaining_coordinates(self) -> int:
        """Place the inner lights, one ring at a time, working inwards.

        The lights of the next ring are the lights wired to the current ring
        that were not seen yet. Each one goes on the free position next to the
        light it is wired to, but only when exactly one free position is left
        there.

        Returns:
            middle_ring_id (int): The ID of the light in the middle of the grid.
        """
        encountered_ids = ring_ids = set(self.corner_ids + self.edge_ids)

        while len(ring_ids) != 1:
            inner_ring_ids = set()

            for edge_id in ring_ids:
                for output_id in self.augmented_wire_connections[edge_id]:
                    if output_id not in encountered_ids:
                        inner_ring_ids.add(output_id)

                        neighbor_coordinates = self.obtain_neighbor_coordinates(
                            coordinate=self.coordinates[edge_id]
                        )
                        neighbor_coordinates = [
                            (x, y)
                            for (x, y) in neighbor_coordinates
                            if not self.coordinate_grid[y][x]
                        ]

                        if len(neighbor_coordinates) == 1:
                            ncs = neighbor_coordinates[
                                0
                            ]  # 'ncs' short for 'neighbor_coordinates'.

                            if not self.coordinate_grid[ncs[1]][ncs[0]]:
                                self.coordinate_grid[ncs[1]][ncs[0]] = output_id
                                self.coordinates[output_id] = (ncs[0], ncs[1])

            encountered_ids.update(inner_ring_ids)
            ring_ids = inner_ring_ids

        middle_ring_id = ring_ids.pop()

        return middle_ring_id

    def check_rotations_and_mirrors(self) -> bool:
        """Check whether the untangled grid has the required orientation.

        The offsets between lights 1, 2 and 3 in the untangled grid are compared
        with the offsets between the coordinates the lighting system puts them
        at. They only all match in the right orientation.

        Returns:
            matches (bool): True if every offset matches.
        """
        matches = True

        for light_ids, reference_offset in self.reference_offsets.items():
            grid_offset = (
                self.coordinates[light_ids[1]][0] - self.coordinates[light_ids[0]][0],
                self.coordinates[light_ids[1]][1] - self.coordinates[light_ids[0]][1],
            )

            if grid_offset != reference_offset:
                matches = False
                break

        return matches

    def map_wire_grid_to_coordinates(self) -> None:
        """Untangle the grid and turn it until lights 1, 2 and 3 line up.

        Each of the 8 orientations (4 starting corners, 2 directions) is laid
        out in turn: first the outer ring, then the inner rings. The search
        stops at the first orientation where the offsets between lights 1, 2 and
        3 match.
        """
        for rotation_value in range(4):
            for mirror_value in range(2):
                self.obtain_corner_and_edge_coordinates(
                    rotation_value=rotation_value,
                    mirror_value=mirror_value,
                )

                self.obtain_all_remaining_coordinates()

                if self.check_rotations_and_mirrors():
                    return

    def translate_to_reference_coordinates(self) -> None:
        """Shift the coordinates of all lights to the lighting system.

        The untangled grid starts at (0, 0), while the lighting system puts
        lights 1, 2 and 3 at coordinates further away. Once the grid has the
        right orientation, the two only differ by a shift. The shift is taken
        from light 1: its coordinates in the lighting system minus its position
        in the grid. Every light in self.coordinates is then moved by it.
        """
        reference_coordinate = self.reference_coordinates[1]
        grid_coordinate = self.coordinates[1]

        shift = (
            reference_coordinate[0] - grid_coordinate[0],
            reference_coordinate[1] - grid_coordinate[1],
        )

        self.coordinates = {
            light_id: (x + shift[0], y + shift[1])
            for light_id, (x, y) in self.coordinates.items()
        }

    def orient_grid_to_find_light_coordinates(self) -> tuple[int, int]:
        """Find the coordinates of light_id once the grid is correctly placed.

        Returns:
            light_coordinates (tuple[int, int]): The coordinates of light_id in
                the lighting system, in the same order as the puzzle.
        """
        self.map_wire_grid_to_coordinates()
        self.translate_to_reference_coordinates()

        light_coordinates = self.coordinates[self.light_id]

        return light_coordinates


@app.cell
def _(example_wire_manual):
    example_reference_coordinates = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }

    example_light_id: int = 7

    example_wire_grid = WireGrid(
        wire_manual=example_wire_manual,
        reference_coordinates=example_reference_coordinates,
        light_id=example_light_id,
    )

    example_light_id_coordinates = (
        example_wire_grid.orient_grid_to_find_light_coordinates()
    )

    assert example_light_id_coordinates == (12, 22)
    return


@app.cell
def _(wire_manual: list[str]):
    reference_coordinates = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    light_id: int = 2026

    wire_grid = WireGrid(
        wire_manual=wire_manual,
        reference_coordinates=reference_coordinates,
        light_id=light_id,
    )

    light_id_coordinates = wire_grid.orient_grid_to_find_light_coordinates()

    assert light_id_coordinates == (31, 47)
    return


if __name__ == "__main__":
    app.run()
