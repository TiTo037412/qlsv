class Node:
    def __init__(self, input) -> None:
        self.left = None
        self.right = None
        self.index = input
        self.row = None

    def append(self, input):
        if self.index:
            if input[0] < self.index:
                if self.left is None:
                    self.left = Node(input)
                else:
                    self.left.append(input)

            elif input > self.index:
                if self.right is None:
                    self.right = Node(input)
                else:
                    self.right.append(input)

        else:
            self.index = input
            self.

    def search(self, value):
        if value < self.index:
            if self.left is None:
                return "Not found"
            return self.left.search(value)

        if value > self.index:
            if self.right is None:
                return "Not found"
            return self.right.search(value)

        else:
            return "Found"


def build_tree(idxs, start, end):
    mid = (end - start) // 2
    new_node = Node(idxs[mid])
    new_node.left = build_tree(idxs, start, mid - 1)
    new_node.right = build_tree(idxs, mid + 1, end)
    return new_node  # root
