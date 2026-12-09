from block_node import BlockType, block_to_block_type
from extract_utils import markdown_to_blocks
from htmlnode import HTMLNode
from parentnode import ParentNode
from split_nodes import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def paragraph_to_html_node(block: str) -> ParentNode:
    text = " ".join(line.strip() for line in block.split("\n"))
    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block: str) -> ParentNode:
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break

    content = block[level + 1 :].strip()
    return ParentNode(f"h{level}", text_to_children(content))


def code_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    code_content = "\n".join(lines[1:-1]) + "\n"
    raw_text_node = TextNode(code_content, TextType.TEXT)
    code_leaf = text_node_to_html_node(raw_text_node)
    code_parent = ParentNode("code", [code_leaf])
    return ParentNode("pre", [code_parent])


def quote_to_html_node(block: str) -> ParentNode:
    lines: list[str] = []
    for line in block.split("\n"):
        stripped = line.lstrip(">")
        stripped = stripped.removeprefix(" ")
        lines.append(stripped)

    content = " ".join(lines)
    return ParentNode("blockquote", text_to_children(content))


def olist_to_html_node(block: str) -> ParentNode:
    items: list[HTMLNode] = []
    for i, line in enumerate(block.split("\n")):
        prefix = f"{i + 1}. "
        idx = len(prefix)
        item_text = line[idx:]
        items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ol", items)


def ulist_to_html_node(block: str) -> ParentNode:
    items: list[HTMLNode] = []
    for line in block.split("\n"):
        item_text = line[2:]
        items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ul", items)


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)

    match block_type:
        case BlockType.CODE:
            return code_to_html_node(block)
        case BlockType.HEADING:
            return heading_to_html_node(block)
        case BlockType.QUOTE:
            return quote_to_html_node(block)
        case BlockType.PARAGRAPH:
            return paragraph_to_html_node(block)
        case BlockType.ORDERED_LIST:
            return olist_to_html_node(block)
        case BlockType.UNORDERED_LIST:
            return ulist_to_html_node(block)


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)
