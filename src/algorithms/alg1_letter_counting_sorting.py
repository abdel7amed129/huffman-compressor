# Algorithm 01: Letter counting and sorting
# Functions: insertion_sort, count_sort_type1, count_sort_type2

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
