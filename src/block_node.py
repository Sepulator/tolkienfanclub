from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(markdown: str) -> BlockType:
    md = markdown.strip()
    lines = md.split("\n")

    if len(lines) == 1 and md.startswith(
        ("# ", "## ", "### ", "#### ", "##### ", "###### ")
    ):
        return BlockType.HEADING

    if md.startswith("```\n") and md.endswith("```") and len(lines) >= 2:
        return BlockType.CODE

    if all(item.startswith(">") for item in lines):
        return BlockType.QUOTE

    if all(item.startswith("- ") for item in lines):
        return BlockType.UNORDERED_LIST

    if all(lines[i].startswith(f"{i + 1}. ") for i in range(len(lines))):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
