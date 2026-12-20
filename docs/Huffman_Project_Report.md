# Huffman Compressor — Technical Report & Complexity Analysis

## 1. Pipeline Architecture & Modules
| # | Stage | Module | Functions / Classes |
|---|-------|--------|---------------------|
| 01 | Letter counting and sorting | `src/algorithms/alg1_letter_counting_sorting.py` | `count_sort_type1`, `count_sort_type2`, `insertion_sort` |
| 02 | Huffman tree | `src/algorithms/alg2_huffman_tree.py` | `build_huffman_tree`, `Node` |
| 03 | Codes and encoder | `src/algorithms/alg3_codes_encoder.py` | `make_codes`, `encode`, `print_letter_table` |
| 04 | Decoder | `src/algorithms/alg4_decoder.py` | `decode` |

---

## 2. Test Input Results Summary
- **Test 1 (`A 3 B 5 C 6 D 9 E 15`, total $38$ characters, $k = 5$ distinct symbols):**
  - **Merges:** `3+5=8`, `6+8=14`, `9+14=23`, `15+23=38` (Root frequency = `38`).
  - **Huffman payload:** **83 bits** (`E:1`, `D:2`, `C:3`, `A:4`, `B:4`).
  - **Comparison (payload only):** 3-bit fixed-size code ($\lceil \log_2 5 \rceil = 3$) takes $38 \times 3 = 114$ bits (Huffman saves **31 bits / 27.2%**); 8-bit ASCII takes $38 \times 8 = 304$ bits (Huffman saves **221 bits / 72.7%**).
- **Test 2 (`"ABRACADABRA"`, $n = 11$ characters, $k = 5$ distinct symbols):**
  - **Sorted counts:** `[('C', 1), ('D', 1), ('B', 2), ('R', 2), ('A', 5)]`.
  - **Huffman payload:** **23 bits** (`01101110100010101101110`), decoded back to `"ABRACADABRA"` (`decode(encode(text)) == text` is `True`).
  - **Comparison (payload only):** 3-bit fixed-size code takes $11 \times 3 = 33$ bits (Huffman saves **10 bits / 30.3%**); 8-bit ASCII takes $11 \times 8 = 88$ bits (Huffman saves **65 bits / 73.9%**).

---

## 3. Step Counts vs. $\Theta$ / Recurrence (Sections 2–4 & 7)
Let $n$ be the message length, $k$ be the number of distinct symbols ($k \le 256$), and $B$ be the number of encoded bits.

| Algorithm | Counter | Test 1 ($n=0, k=5$) | Test 2 ($n=11, k=5, B=23$) | $\Theta$ / Recurrence from Sections | How the Counts Match Theory |
|---|---|---:|---:|---|---|
| **01 Count** | `alg1_count` | `0` | `11` | $\Theta(n)$ | Counts each input character once ($11 = n$; $0$ when counts are given directly). |
| **01 Sort** | `alg1_sort` | `4` | `8` | $\Theta(k^2)$ worst, $\Theta(k)$ best | Test 1 is already sorted ($k - 1 = 4$ comparisons); Test 2 is unsorted ($8 \le \frac{5 \times 4}{2} = 10$). |
| **02 Tree** | `alg2` | `9` | `10` | $\Theta(k^2)$ ($k - 1$ merges + sorted insertion) | $4$ merges + $5$ insertion comparisons $= 9$ in Test 1; $4$ merges + $6$ comparisons $= 10$ in Test 2. |
| **03 Codes & Encode** | `alg3` | `9` | `20` | $\Theta(k + n)$, tree walk $T(k) = 2k - 1$ | Tree has $2(5) - 1 = 9$ nodes (`make_codes`); Test 2 adds $11$ char lookups ($9 + 11 = 20$). |
| **04 Decoder** | `alg4` | `0` | `23` | $\Theta(B)$ (1 tree step per encoded bit) | Walks exactly $1$ edge per bit: $23 = B$ steps on Test 2 (and $0$ when no text is encoded in Test 1). |

---

## 4. When Huffman Coding Is Worth It and When It Is Not

### When Huffman Coding Is Worth It
- **Skewed character frequencies:** When a few symbols appear much more often than others (e.g., `'A'` is $5/11$ of `"ABRACADABRA"` and `'E'` is $15/38$ in Test 1), Huffman assigns short codes (1–2 bits) to frequent symbols and longer codes (3–4 bits) to rare ones, beating fixed-size $\lceil \log_2 k \rceil$-bit codes by ~27–30% on the test inputs and 30–50%+ on natural English text.
- **Sufficiently long messages:** Because the decoder needs the code table (or symbol frequencies) to rebuild the tree, the message must be long enough for the payload bit savings to outweigh the table overhead.

### When Huffman Coding Is Not Worth It (What We Would Choose Instead)
- **Uniform or near-uniform frequencies:** If all $k$ symbols have roughly equal counts, every Huffman code has length $\approx \lceil \log_2 k \rceil$, saving almost $0$ bits over a fixed-size code while still paying the code-table cost. A **fixed-size $\lceil \log_2 k \rceil$-bit code** is simpler and avoids table overhead (or matches/beats total size).
- **Very short messages (table cost > savings):** Storing a 5-symbol table (e.g., $k = 5$ pairs of 8-bit char + code length/bits, roughly $5 \times (8 + 8) = 80$ bits minimum) on `"ABRACADABRA"` makes total size $23 + 80 = 103$ bits, which is **worse than 8-bit ASCII ($88$ bits)** and **3-bit fixed-size ($33$ bits without table)**. For short strings, raw **ASCII** or **fixed-size coding** is better.
- **Single-symbol or already-compressed/random data:** A single-character string (e.g., `"AAAA"`) needs 1 bit per character plus table overhead (run-length encoding is far better), and random/already-compressed bytes have near-uniform frequencies so Huffman cannot compress them.
