import unittest

from split_nodes import split_nodes_delimiter, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_node(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, result_nodes)

    def test_nodes(self):
        nodes = [
            TextNode("This is text with a **bold block** word", TextType.TEXT),
            TextNode("`code block`", TextType.CODE),
            TextNode("_italic block_", TextType.ITALIC),
        ]
        new_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        result_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold block", TextType.BOLD),
            TextNode(" word", TextType.TEXT),
            TextNode("`code block`", TextType.CODE),
            TextNode("_italic block_", TextType.ITALIC),
        ]
        self.assertEqual(new_nodes, result_nodes)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![first image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode(
                    "first image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"
                ),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [first link](https://boot.dev/first_link) and another [second link](https://boot.dev/second_link)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("first link", TextType.LINK, "https://boot.dev/first_link"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://boot.dev/second_link"),
            ],
            new_nodes,
        )


if __name__ == "__main__":
    unittest.main()
