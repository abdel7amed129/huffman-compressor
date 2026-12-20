# Algorithm 03: Codes and encoder
# Functions: make_codes, encode, print_letter_table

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
