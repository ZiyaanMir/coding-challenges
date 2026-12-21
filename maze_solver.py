from __future__ import annotations


class Node:
    def __init__(self, top: Node | None = None,
                 bottom: Node | None = None, left: Node | None = None,
                 right: Node | None = None, starting_node: bool = False,
                 goal_node: bool = False, x: int = 0, y: int = 0):

        self.connection = {'top': top, 'bottom': bottom,
                           'left': left, 'right': right}
        self.starting_node = starting_node
        self.goal_node = goal_node
        self.x: int = x
        self.y: int = y


class Maze:

    def __init__(self, starting_node: Node, goal_node: Node, nodes: list[Node], nodes_with_position: dict = {}):
        self.grid_size = [0, 0, 0, 0]  # [-x, +x, -y, +y]
        self.starting_node = starting_node
        self.nodes_with_position = nodes_with_position
        self.find_position(starting_node)
        self.goal_node = goal_node
        self.nodes = nodes
        for node in nodes:
            self.find_position(node)
            self.reverse_reference(node)
        self.find_position(goal_node)
        self.reverse_reference(goal_node)

    def reverse_reference(self, node):
        connections = [node.connection['top'], node.connection['bottom'],
                       node.connection['left'], node.connection['right']]
        rev_positions = ["bottom", "top", "right", "left"]
        for i in range(4):
            if connections[i] is None:
                continue
            connections[i].connection[rev_positions[i]] = node
            print(rev_positions[i])

    def find_position(self, node: Node):
        if not node.starting_node:

            # Get all connecting nodes
            top = node.connection['top']
            bottom = node.connection['bottom']
            right = node.connection['right']
            left = node.connection['left']

            list_of_connections = [top, bottom, right, left]

            # Check if the node has any connections
            if top is None and bottom is None and right is None and left is None:
                raise ValueError(
                    "Node has no connections, either add connection or change node order")

            # Get reletive position according to all connecting nodes
            positions = []
            offsets = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            for connection, offset in zip(list_of_connections, offsets):
                # if connection exists
                if connection is None:
                    continue
                positions += [(connection.x + offset[0],
                               connection.y + offset[1])]

            # Check if reletive position according to all connecting nodes is the same
            print(positions)
            x1 = positions[0][0]
            y1 = positions[0][1]
            positions_same = True
            for position in positions:
                x2 = position[0]
                y2 = position[1]
                if x1 != x2 or y1 != y2:
                    positions_same = False
                    break

            # Raise an exception if positions dont match
            if not (positions_same):
                raise ValueError("Invalid Grid Creation")

            node.x = positions[0][0]
            node.y = positions[0][1]
            # Check for overlapping nodes
            if self.overlapping_nodes(node.x, node.y):
                raise ValueError("Overlapping Nodes")
        else:
            node.x = 0
            node.y = 0
        self.nodes_with_position[(node.x, node.y)] = node

        # Update grid size
        if node.x < self.grid_size[0]:
            self.grid_size[0] = node.x
        if node.x > self.grid_size[1]:
            self.grid_size[1] = node.x
        if node.y < self.grid_size[2]:
            self.grid_size[2] = node.y
        if node.y > self.grid_size[3]:
            self.grid_size[3] = node.y

    def overlapping_nodes(self, x, y):
        all_position = list(self.nodes_with_position.keys())

        for position in all_position:
            if x == position[0] and y == position[1]:
                return True

        return False

    def get_node_by_position(self, x, y):
        try:
            return self.nodes_with_position[(x, y)]
        except Exception:
            return 0

    def draw(self):
        print(f"Grid Size: {self.grid_size}")
        # print(self.nodes_with_position)
        maze = []
        for y in range(self.grid_size[3], (self.grid_size[2] - 1), -1):
            row = []
            for x in range(self.grid_size[0], (self.grid_size[1] + 1)):
                # row += [self.get_node_by_position(x, y)]
                node = self.get_node_by_position(x, y)
                if node == 0:
                    print("  ", end="")
                elif node.connection['left'] is None and node.connection['top'] is None:
                    print("|‾", end="")
                elif node.connection['left'] is None and node.connection['top'] is not None:
                    print("| ", end="")
                elif node.connection['left'] is not None and node.connection['top'] is None:
                    print("‾‾", end="")
                elif node.connection['left'] is not None and node.connection['top'] is not None:
                    print("  ", end="")
                if node == 0:
                    print(" ", end="")
                elif node.connection['right'] is None:
                    print("|", end="")
                elif node.connection['right'] is not None and node.connection['top'] is None:
                    print("‾", end="")
                elif node.connection['right'] is not None and node.connection['top'] is not None:
                    print(" ", end="")
            print()
            for x in range(self.grid_size[0], (self.grid_size[1] + 1)):
                # row += [self.get_node_by_position(x, y)]
                node = self.get_node_by_position(x, y)
                if node == 0:
                    print("  ", end="")
                elif node.connection['left'] is None and node.connection['bottom'] is None:
                    print("|_", end="")
                elif node.connection['left'] is None and node.connection['bottom'] is not None:
                    print("| ", end="")
                elif node.connection['left'] is not None and node.connection['bottom'] is None:
                    print("__", end="")
                elif node.connection['left'] is not None and node.connection['bottom'] is not None:
                    print("  ", end="")
                if node == 0:
                    print(" ", end="")
                elif node.connection['right'] is None:
                    print("|", end="")
                elif node.connection['right'] is not None and node.connection['bottom'] is None:
                    print("_", end="")
                elif node.connection['right'] is not None and node.connection['bottom'] is not None:
                    print(" ", end="")
            print()


# def main():
    # Creating node
    # starting_node = Node(starting_node=True)
    # n1 = Node(top=starting_node)
    # n2 = Node(top=n1)
    # n3 = Node(top=n2)
    # n4 = Node(bottom=starting_node)
    # n5 = Node(right=n2)
    # goal_node = Node(goal_node=True, top=n3)

    # Maze1 = Maze(starting_node=starting_node,
    #              goal_node=goal_node, nodes=[n1, n4, n2, n5, n3])

    # Maze1.draw()

def main():
    starting_node = Node(starting_node=True)
    nodes = []

    def add(parent, direction):
        node = Node(**{direction: parent})
        nodes.append(node)
        return node

    # Main winding route
    a = add(starting_node, "top")
    b = add(a, "top")
    c = add(b, "top")
    d = add(c, "right")
    e = add(d, "right")
    f = add(e, "bottom")
    g = add(f, "bottom")
    h = add(g, "left")
    i = add(h, "bottom")
    j = add(i, "right")
    k = add(j, "bottom")

    # Branch from the upper route
    p = add(a, "left")
    q = add(p, "bottom")
    r = add(q, "bottom")
    s = add(r, "left")
    t = add(s, "top")
    add(t, "top")

    # Another branch with a few turns
    v = add(d, "top")
    w = add(v, "top")
    x = add(w, "right")
    y = add(x, "right")
    add(y, "bottom")

    # Lower dead end
    branch = add(g, "right")
    add(branch, "bottom")

    goal_node = Node(goal_node=True, bottom=k)

    maze = Maze(
        starting_node=starting_node,
        goal_node=goal_node,
        nodes=nodes,
        nodes_with_position={},
    )
    maze.draw()


if __name__ == "__main__":
    main()
