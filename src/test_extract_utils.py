import unittest

from extract_utils import extract_markdown_images, extract_markdown_links


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_lins(self):
        matches = extract_markdown_links(
            "This is text with an [link](https://boot.dev)"
        )
        self.assertListEqual([("link", "https://boot.dev")], matches)


if __name__ == "__main__":
    unittest.main()
