# Huffman Compressor

[![CI](https://github.com/abdel7amed129/huffman-compressor/actions/workflows/ci.yml/badge.svg)](https://github.com/abdel7amed129/huffman-compressor/actions/workflows/ci.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)

Lossless data compression implementing **Huffman coding from scratch in Python** (with no external dependencies), featuring step-count instrumentation, asymptotic complexity analysis, and an automated unit test suite.

## Features

- **Interactive CLI Menu** (`src/huffman_compressor.py`) with built-in test cases and custom input support.
- **Two Input Modes:**
  - **Type 1 (Raw Message):** Counts character frequencies (ASCII 0–255) and sorts them using insertion sort.
  - **Type 2 (Explicit Counts):** Parses space-separated `(char, count)` pairs (e.g., `A 3 B 5 C 6 D 9 E 15`) and validates/sorts them.
- **Step-by-Step Huffman Tree Trace:** Prints each merge operation and root frequency.
- **Code Table Output:** Displays `letter`, `count`, `code`, `length`, and total `bits`.
- **Round-Trip Verification:** Encodes and decodes messages and verifies `decode(encode(text)) == text`.
- **Empirical Step Counters:** Tracks `alg1_count`, `alg1_sort`, `alg2`, `alg3`, and `alg4` alongside their theoretical $\Theta$ bounds.

## Repository Structure

```text
huffman-compressor/
├── .github/
│   └── workflows/
│       └── ci.yml                            # GitHub Actions CI (Python 3.10–3.12)
├── .gitignore
├── README.md
├── src/
│   ├── __init__.py
│   ├── huffman_compressor.py                 # Main CLI & full pipeline
│   └── algorithms/
│       ├── alg1_letter_counting_sorting.py   # Alg 01: Counting & insertion sort
│       ├── alg2_huffman_tree.py              # Alg 02: Node & Huffman tree builder
│       ├── alg3_codes_encoder.py             # Alg 03: Prefix codes & encoder
│       └── alg4_decoder.py                   # Alg 04: Bitstream decoder
├── tests/
│   └── test_huffman.py                       # Unit tests (unittest)
├── notebooks/
│   └── HuffmanCompressor_FullProject.ipynb   # Full Jupyter notebook walkthrough
└── docs/
    ├── Huffman_Project_Report.md             # Technical report & complexity analysis
    ├── Program_Output_Test_Input.pdf         # Printed test output
    └── test_outputs.txt                      # Verified CLI output logs
```

## Getting Started

### Prerequisites

- **Python 3.10+** (uses `match`/`case` statements and `Node | None` union type hints).

### Run the Program

```bash
python src/huffman_compressor.py
```

Menu options:
1. Run Test 1 (letter counts: `A 3 B 5 C 6 D 9 E 15`)
2. Run Test 2 (message: `ABRACADABRA`)
3. Run with custom letter counts (Type 2)
4. Run with custom message (Type 1)
5. Show steps counted so far
0. Exit

### Running Tests

```bash
python -m unittest discover -s tests -v
```

## Test Results Summary

| Test Case | Input | Distinct Symbols ($k$) | Huffman Payload | Fixed-Size ($\lceil \log_2 k \rceil$-bit) | 8-bit ASCII | Savings vs. Fixed / ASCII |
|---|---|---:|---:|---:|---:|---|
| **Test 1** | `A 3 B 5 C 6 D 9 E 15` (38 chars) | 5 | **83 bits** | 114 bits | 304 bits | **27.2%** / **72.7%** |
| **Test 2** | `"ABRACADABRA"` (11 chars) | 5 | **23 bits** | 33 bits | 88 bits | **30.3%** / **73.9%** |

> In Test 2, `decode(encode("ABRACADABRA")) == "ABRACADABRA"` is verified as `True`. Full details and discussion on when Huffman coding is worthwhile are in [docs/Huffman_Project_Report.md](docs/Huffman_Project_Report.md).

## Complexity Analysis

Let $n$ be the message length, $k$ be the number of distinct symbols ($k \le 256$), and $B$ be the number of encoded bits.

| Algorithm | Counter | Test 1 ($n=0, k=5$) | Test 2 ($n=11, k=5, B=23$) | Theoretical Complexity |
|---|---|---:|---:|---|
| **01 Count** | `alg1_count` | `0` | `11` | $\Theta(n)$ |
| **01 Sort** | `alg1_sort` | `4` | `8` | $\Theta(k^2)$ worst / $\Theta(k)$ best |
| **02 Tree** | `alg2` | `9` | `10` | $\Theta(k^2)$ ($k - 1$ merges + sorted insertion) |
| **03 Codes & Encode** | `alg3` | `9` | `20` | $\Theta(k + n)$ (tree walk $2k - 1$ + encode $n$ chars) |
| **04 Decoder** | `alg4` | `0` | `23` | $\Theta(B)$ (1 tree step per encoded bit) |

## Architecture & Modules

| # | Stage | Description | Source File |
|---|---|---|---|
| 01 | Letter counting & sorting | Frequency counting (`0`–`255`) & stable insertion sort | [alg1_letter_counting_sorting.py](src/algorithms/alg1_letter_counting_sorting.py) |
| 02 | Huffman tree | Binary tree construction via greedy minimum-frequency merges | [alg2_huffman_tree.py](src/algorithms/alg2_huffman_tree.py) |
| 03 | Codes & encoder | Prefix-free code generation & message encoding | [alg3_codes_encoder.py](src/algorithms/alg3_codes_encoder.py) |
| 04 | Decoder | Bit-by-bit tree traversal & validation | [alg4_decoder.py](src/algorithms/alg4_decoder.py) |

## Documentation

- [Technical Report & Complexity Analysis (Markdown)](docs/Huffman_Project_Report.md)
- [Program Output Test Input (PDF)](docs/Program_Output_Test_Input.pdf)
- [Verified Program Outputs (TXT)](docs/test_outputs.txt)
- [Full Project Notebook](notebooks/HuffmanCompressor_FullProject.ipynb)
