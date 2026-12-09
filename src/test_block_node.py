import unittest

from block_node import BlockType, block_to_block_type


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_block_type_heading(self):
        md = "# Title"
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.HEADING,
            block_type,
        )

    def test_block_type_code(self):
        md = """
```
np = revert("text")
print(np)
```"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.CODE,
            block_type,
        )

    def test_block_type_quote(self):
        md = """
> quote
>text
"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.QUOTE,
            block_type,
        )

    def test_block_type_unordered(self):
        md = """
- first
- second
- third
"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.UNORDERED_LIST,
            block_type,
        )

    def test_block_type_ordered(self):
        md = """
1. first
2. second
3. third
"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.ORDERED_LIST,
            block_type,
        )

    def test_block_type_not_ordered(self):
        md = """
1. first
0. second
3. third
"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.PARAGRAPH,
            block_type,
        )

    def test_block_type_paragraph(self):
        md = """
nothing special"""
        block_type = block_to_block_type(md)
        self.assertEqual(
            BlockType.PARAGRAPH,
            block_type,
        )


if __name__ == "__main__":
    unittest.main()
