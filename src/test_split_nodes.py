import unittest

from split_nodes import split_nodes_delimiter
from textnode import TextNode, TextType, text_node_to_html_node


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


if __name__ == "__main__":
    unittest.main()
