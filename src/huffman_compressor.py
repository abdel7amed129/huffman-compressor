"""
Huffman Compressor

Lossless text compression implementing Huffman coding from scratch in Python:
- Stage 01: Character frequency counting and insertion sort
- Stage 02: Huffman tree construction
- Stage 03: Prefix-free code generation and bitstream encoding
- Stage 04: Bitstream decoding
"""

# Step counters for the counts table.
steps = {
    "alg1_count": 0,   # additions made while counting letters
    "alg1_sort": 0,    # comparisons made by insertion sort
    "alg2": 0,         # Algorithm 2
    "alg3": 0,         # Algorithm 3
    "alg4": 0,         # Algorithm 4
}

def reset_steps():
    for k in steps:
        steps[k] = 0


def insertion_sort(arr):
    """Sort (char, count) pairs by count, ascending. Strict < keeps it stable.
    Every comparison of two counts adds 1 to steps['alg1_sort']."""
    for i in range(1, len(arr)):
        for j in range(i, 0, -1):
            steps["alg1_sort"] += 1
            if arr[j][1] < arr[j - 1][1]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
            else:
                break
    return arr


def count_sort_type1(text):
    """Input: a message. Output: sorted list of (char, count)."""
    cnt = [0] * 256                      # count array
    skipped = 0
    for ch in text:
        if ord(ch) < 256:
            cnt[ord(ch)] += 1
            steps["alg1_count"] += 1
        else:
            skipped += 1
    if skipped:
        print(f"Warning: {skipped} character(s) outside the 0-255 range were ignored.")

    arr = []
    for i in range(256):
      if cnt[i]>0:
        arr.append((chr(i), cnt[i]))

    return insertion_sort(arr)


def count_sort_type2(text):
    """Input: a line like 'A 3 B 5 C 6'. Output: sorted list of (char, count)."""
    arr = text.split()
    if len(arr) == 0 or len(arr) % 2 != 0:
        print("Invalid input: every letter needs a count (example: A 3 B 5 C 6)")
        return []

    ret, seen = [], set()
    for i in range(0, len(arr), 2):
        ch, c = arr[i], arr[i + 1]
        if len(ch) != 1:
            print(f"Invalid input: '{ch}' is not a single letter")
            return []
        if ch in seen:
            print(f"Invalid input: letter '{ch}' appears twice")
            return []
        if not c.isdigit() or int(c) <= 0:
            print(f"Invalid input: '{c}' is not a positive whole number")
            return []
        seen.add(ch)
        ret.append((ch, int(c)))
    return insertion_sort(ret)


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


def make_codes(root):
    codes = {}
    def walk(node, path):
      if node is None:
        return
      steps['alg3'] += 1
      if node.char is not None:
        codes[node.char] = path or "0"
      else:
        walk(node.left, path + "0")
        walk(node.right, path + "1")

    walk(root,"")
    return codes


def encode(text, codes):
    result = []
    for ch in text:
      result.append(codes[ch])
      steps['alg3'] += 1
    return "".join(result)


def print_letter_table(sorted_counts, codes):
    """Required output: letter | count | code | code length | bits."""
    print(f"\n{'letter':<8}{'count':<8}{'code':<14}{'length':<8}{'bits':<6}")
    print("-" * 44)
    total_count, total_bits = 0, 0
    for ch, c in sorted_counts:
        code_ = codes[ch]
        shown = repr(ch) if ch.isspace() else ch
        print(f"{shown:<8}{c:<8}{code_:<14}{len(code_):<8}{c * len(code_):<6}")
        total_count += c
        total_bits += c * len(code_)
    print("-" * 44)
    print(f"{'total':<8}{total_count:<8}{'':<14}{'':<8}{total_bits:<6}")


def decode(bits, root):
    if root is None:
        return ""

    # Special case: the tree has only one character.
    if root.char is not None:
        for bit in bits:
            if bit != "0":
                raise ValueError("Invalid bit for a one-character Huffman tree.")
            steps["alg4"] += 1
        return root.char * len(bits)

    decoded_text = ""
    current = root

    for bit in bits:
        steps["alg4"] += 1

        if bit == "0":
            current = current.left
        elif bit == "1":
            current = current.right
        else:
            raise ValueError("The encoded message must contain only 0 and 1.")

        if current is None:
            raise ValueError("Invalid encoded bits for this Huffman tree.")

        if current.char is not None:
            decoded_text += current.char
            current = root

    if current is not root:
        raise ValueError("The encoded bits end before a character is complete.")

    return decoded_text


def run_pipeline(sorted_counts, text=None):
    """sorted_counts comes from Algorithm 1. text is None when the input was a list of counts."""
    if not sorted_counts:
        return

    print("\n[Alg 1] Sorted counts:", sorted_counts)

    # get the root of the tree (algo 2)
    root = build_huffman_tree(sorted_counts)

    # make the codes for each character (algo 3)
    codes = make_codes(root)
    print_letter_table(sorted_counts, codes)

    # encode the message (turn it into bits) (algo 3)
    bits = None
    clean_text = None
    if text is not None:
        clean_text = "".join(ch for ch in text if ch in codes)
        bits = encode(clean_text, codes)
        if bits:
            print("\nEncoded bits:", bits, f"({len(bits)} bits)")

    # decode the message (return the original message from the encoded bits) (algo 4)
    if clean_text is not None and bits is not None:
        decoded = decode(bits, root)
        print("Decoded text:", decoded)
        print("decode(encode(text)) == text ->", decoded == clean_text)


def print_counts_table():
    complexity = {
        "alg1_count": "Theta(n) (0 when counts given directly)",
        "alg1_sort": "Theta(k^2) worst / Theta(k) best",
        "alg2": "Theta(k^2) (k - 1 merges + sorted insertion)",
        "alg3": "Theta(k + n) (tree walk 2k - 1 + encode n chars)",
        "alg4": "Theta(B) (1 tree step per encoded bit B)",
    }
    print("\nSteps counted")
    print("-" * 70)
    print(f"{'algorithm':<14}{'steps':<10}{'Theta / recurrence'}")
    print("-" * 70)
    for k, v in steps.items():
        print(f"{k:<14}{v:<10}{complexity.get(k, '')}")
    print("-" * 70)


def main_menu():
    while True:
        print("\n================ HUFFMAN COMPRESSOR MENU ================")
        print("1. Run Test 1 (letter counts: A 3 B 5 C 6 D 9 E 15)")
        print("2. Run Test 2 (message: ABRACADABRA)")
        print("3. Run with custom letter counts (type 2)")
        print("4. Run with custom message (type 1)")
        print("5. Show steps counted so far")
        print("0. Exit")
        print("=========================================================")

        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                reset_steps()
                run_pipeline(count_sort_type2("A 3 B 5 C 6 D 9 E 15"))
            case "2":
                reset_steps()
                msg = "ABRACADABRA"
                run_pipeline(count_sort_type1(msg), msg)
            case "3":
                reset_steps()
                line = input("Enter counts (example: A 3 B 5 C 6): ")
                run_pipeline(count_sort_type2(line))
            case "4":
                msg = input("Enter your message: ")
                reset_steps()
                run_pipeline(count_sort_type1(msg), msg)
            case "5":
                print_counts_table()
            case "0":
                print("Exiting Huffman Compressor.")
                break
            case _:
                print("Invalid choice, please enter 1, 2, 3, 4, 5 or 0.")


if __name__ == "__main__":
    main_menu()
