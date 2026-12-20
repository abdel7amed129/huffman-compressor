import contextlib
import io
import unittest

from src.huffman_compressor import (
    build_huffman_tree,
    count_sort_type1,
    count_sort_type2,
    decode,
    encode,
    make_codes,
    reset_steps,
    steps,
)


def _assert_prefix_free(test_case: unittest.TestCase, codes: dict[str, str]) -> None:
    code_list = list(codes.values())
    for i, a in enumerate(code_list):
        for j, b in enumerate(code_list):
            if i != j:
                test_case.assertFalse(
                    b.startswith(a),
                    f"Code {a!r} is a prefix of {b!r}",
                )


class TestHuffmanCompressor(unittest.TestCase):
    def setUp(self) -> None:
        reset_steps()

    def test_count_sort_type1_abracadabra(self) -> None:
        sorted_counts = count_sort_type1("ABRACADABRA")
        self.assertEqual(
            sorted_counts,
            [("C", 1), ("D", 1), ("B", 2), ("R", 2), ("A", 5)],
        )
        self.assertEqual(steps["alg1_count"], 11)
        self.assertEqual(steps["alg1_sort"], 8)

    def test_count_sort_type2_valid(self) -> None:
        sorted_counts = count_sort_type2("A 3 B 5 C 6 D 9 E 15")
        self.assertEqual(
            sorted_counts,
            [("A", 3), ("B", 5), ("C", 6), ("D", 9), ("E", 15)],
        )
        self.assertEqual(steps["alg1_count"], 0)
        self.assertEqual(steps["alg1_sort"], 4)

    def test_count_sort_type2_invalid_inputs(self) -> None:
        invalid_cases = [
            "",
            "A 3 B",
            "AB 3",
            "A 3 A 5",
            "A 0",
            "A -2",
            "A xyz",
        ]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            for bad_input in invalid_cases:
                with self.subTest(bad_input=bad_input):
                    self.assertEqual(count_sort_type2(bad_input), [])

    def test_huffman_tree_and_prefix_free_codes_test1(self) -> None:
        sorted_counts = count_sort_type2("A 3 B 5 C 6 D 9 E 15")
        with contextlib.redirect_stdout(io.StringIO()):
            root = build_huffman_tree(sorted_counts)
        self.assertIsNotNone(root)
        self.assertEqual(root.freq, 38)

        codes = make_codes(root)
        _assert_prefix_free(self, codes)

        total_bits = sum(count * len(codes[ch]) for ch, count in sorted_counts)
        self.assertEqual(total_bits, 83)
        self.assertEqual(steps["alg2"], 9)
        self.assertEqual(steps["alg3"], 9)

    def test_encode_decode_roundtrip_abracadabra(self) -> None:
        text = "ABRACADABRA"
        sorted_counts = count_sort_type1(text)
        with contextlib.redirect_stdout(io.StringIO()):
            root = build_huffman_tree(sorted_counts)
        codes = make_codes(root)
        _assert_prefix_free(self, codes)

        bits = encode(text, codes)
        self.assertEqual(len(bits), 23)
        self.assertEqual(decode(bits, root), text)

        self.assertEqual(steps["alg2"], 10)
        self.assertEqual(steps["alg3"], 20)
        self.assertEqual(steps["alg4"], 23)

    def test_single_character_message(self) -> None:
        text = "AAAAA"
        sorted_counts = count_sort_type1(text)
        with contextlib.redirect_stdout(io.StringIO()):
            root = build_huffman_tree(sorted_counts)
        codes = make_codes(root)
        self.assertEqual(codes, {"A": "0"})

        bits = encode(text, codes)
        self.assertEqual(bits, "00000")
        self.assertEqual(decode(bits, root), text)

    def test_empty_input(self) -> None:
        self.assertEqual(count_sort_type1(""), [])
        self.assertIsNone(build_huffman_tree([]))
        self.assertEqual(decode("", None), "")

    def test_decode_invalid_bits_raises(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            root = build_huffman_tree(count_sort_type1("ABRACADABRA"))
        with self.assertRaises(ValueError):
            decode("012", root)

        codes = make_codes(root)
        valid_bits = encode("ABRACADABRA", codes)
        # Truncating to 1 bit leaves traversal mid-character (unless 1-bit code).
        # Appending an incomplete prefix like a multi-bit code prefix guarantees truncation.
        truncated = valid_bits + codes["C"][:-1]
        with self.assertRaises(ValueError):
            decode(truncated, root)

        with contextlib.redirect_stdout(io.StringIO()):
            single_root = build_huffman_tree(count_sort_type1("AAAA"))
        with self.assertRaises(ValueError):
            decode("01", single_root)

    def test_roundtrip_various_messages(self) -> None:
        messages = [
            "hello world!",
            "The quick brown fox jumps over the lazy dog 12345.",
            "aabbccddeeffgghhii",
            "   \n\t  spacing  ",
        ]
        for msg in messages:
            with self.subTest(msg=msg):
                reset_steps()
                sorted_counts = count_sort_type1(msg)
                with contextlib.redirect_stdout(io.StringIO()):
                    root = build_huffman_tree(sorted_counts)
                codes = make_codes(root)
                _assert_prefix_free(self, codes)
                bits = encode(msg, codes)
                self.assertTrue(set(bits).issubset({"0", "1"}))
                self.assertEqual(decode(bits, root), msg)


if __name__ == "__main__":
    unittest.main()
