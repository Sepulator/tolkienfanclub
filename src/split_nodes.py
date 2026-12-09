from typing import Literal

from extract_utils import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType,
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")
        temp_nodes: list[TextNode] = []

        for i in range(len(parts)):
            if parts[i] == "":
                continue
            if i % 2 != 0:
                temp_nodes.append(TextNode(parts[i], text_type))
            else:
                temp_nodes.append(TextNode(parts[i], TextType.TEXT))

        new_nodes.extend(temp_nodes)
    return new_nodes


def split_nodes(
    old_nodes: list[TextNode], text_type: Literal[TextType.IMAGE, TextType.LINK]
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        current_text = node.text
        matches = (
            extract_markdown_images(node.text)
            if text_type == TextType.IMAGE
            else extract_markdown_links(node.text)
        )

        if not matches:
            new_nodes.append(node)
            continue

        for match in matches:
            text, link = match
            delimiter = (
                f"![{text}]({link})"
                if text_type == TextType.IMAGE
                else f"[{text}]({link})"
            )
            parts = current_text.split(delimiter, 1)

            if len(parts) != 2:
                raise ValueError("invalid markdown: image section not closed")

            if parts[0] != "":
                new_nodes.append(TextNode(parts[0], TextType.TEXT))

            new_nodes.append(TextNode(text, text_type, link))
            current_text = parts[1]

        if current_text != "":
            new_nodes.append(TextNode(current_text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    return split_nodes(old_nodes, TextType.LINK)


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    return split_nodes(old_nodes, TextType.IMAGE)


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes: list[TextNode] = [TextNode(text, TextType.TEXT)]

    for item in TextType:
        match item:
            case item.BOLD:
                nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
            case item.CODE:
                nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
            case item.ITALIC:
                nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
            case item.IMAGE:
                nodes = split_nodes_image(nodes)
            case item.LINK:
                nodes = split_nodes_link(nodes)

    return nodes
