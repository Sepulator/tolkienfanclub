import re


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks: list[str] = []

    for item in markdown.split("\n\n"):
        if not item:
            continue
        blocks.append(item.strip())

    return blocks
