# Algorithm 02: Huffman tree
# Class & Function: Node, build_huffman_tree

class Node:
    """
    A node of the Huffman tree. Leaves have a char; internal nodes have char = None.

    A node has two children: left and right.
    and also it has a freq which is the sum of the frequencies of its children.

    """
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right


def build_huffman_tree(sorted_counts: list[tuple[str, int]]) -> Node | None:
    if not sorted_counts:
        return None

    nodes = [Node(char, count) for char, count in sorted_counts]
    print("\n[Alg 2] Huffman Tree Merges:")

    while len(nodes) > 1:
        left = nodes.pop(0)
        right = nodes.pop(0)
        parent = Node(None, left.freq + right.freq, left, right)
        steps["alg2"] += 1  # counting each merge/addition

        left_label = left.char if left.char is not None else f"({left.freq})"
        right_label = right.char if right.char is not None else f"({right.freq})"
        print(f"  Merge: {left_label}:{left.freq} + {right_label}:{right.freq} = {parent.freq}")

        # Insert parent in sorted order (same idea as insertion sort)
        i = 0
        while i < len(nodes):
            steps["alg2"] += 1  # counting comparisons
            if nodes[i].freq <= parent.freq:
                i += 1
            else:
                break
        nodes.insert(i, parent)

    print(f"  Root frequency: {nodes[0].freq}")
    return nodes[0]
