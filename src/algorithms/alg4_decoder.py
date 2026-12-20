# Algorithm 04: Decoder
# Function: decode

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
