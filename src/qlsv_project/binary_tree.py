class Node:
    def __init__(self, pair) -> None:
        self.left = None
        self.right = None
        self.value, self.row = pair

    def append(self, pair):
        value, _ = pair

        if value < self.value:
            if self.left is None:
                self.left = Node(pair)
            else:
                self.left.append(pair)

        elif value > self.value:
            if self.right is None:
                self.right = Node(pair)
            else:
                self.right.append(pair)

    def search(self, value):
        if value < self.value:
            if self.left is None:
                return "Not found"
            return self.left.search(value)

        if value > self.value:
            if self.right is None:
                return "Not found"
            return self.right.search(value)

        else:
            return "Found"


def balance_create_root(pairs):
    root = Node(pairs[len(pairs) // 2])
    return root


def balance_build_tree(pairs, root, start, end):
    if start >= end:
        return

    mid = (start + end) // 2
    root.append(pairs[mid])
    balance_build_tree(pairs, root, start, mid - 1)
    balance_build_tree(pairs, root, mid + 1, end)


def build_tree(pairs, start, end):
    root = balance_create_root(pairs)
    balance_build_tree(pairs, root, start, end)
