from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        if delimiter not in node.text:
            raise Exception("invalid Markdown syntax")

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
